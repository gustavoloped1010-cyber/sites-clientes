// Gera /<slug>/index.html (e /<slug>/painel/index.html no produto "agenda")
// Uso: node _gerador/build.mjs            -> todos os clientes
//      node _gerador/build.mjs <slug>     -> só um cliente
import fs from 'node:fs'; import path from 'node:path';
const root = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const G = path.join(root, '_gerador');
const sbCfg = JSON.parse(fs.readFileSync(path.join(G, 'supabase.json'), 'utf8'));
const tplSite = fs.readFileSync(path.join(G, 'templates/site.html'), 'utf8');
const tplPainel = fs.readFileSync(path.join(G, 'templates/painel.html'), 'utf8');
const only = process.argv[2];
const esc = s => String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;');
for (const f of fs.readdirSync(path.join(G, 'clientes')).filter(f => f.endsWith('.json'))) {
  const c = JSON.parse(fs.readFileSync(path.join(G, 'clientes', f), 'utf8'));
  if (only && c.slug !== only) continue;
  for (const k of ['slug','nome','tema','produto','modo','whatsapp','horarios','servicos']) if (c[k] === undefined) throw new Error(f + ': falta ' + k);
  if (!/^[a-z0-9-]+$/.test(c.slug)) throw new Error(f + ': slug inválido');
  const cfg = { ...c, intervalo_min: c.intervalo_min || 30, supabase: { url: sbCfg.url, anon: sbCfg.anon }, email_dominio: sbCfg.email_dominio };
  if (cfg.modo === 'real' && cfg.painel) delete cfg.painel.senha_demo; // nunca publicar senha real
  const json = JSON.stringify(cfg).replace(/</g, '\\u003c');
  const fill = t => t.replace('/*CONFIG*/{}', json)
    .replaceAll('__TITULO__', esc(c.nome + (c.cidade ? ' | ' + c.cidade : '')))
    .replaceAll('__DESCRICAO__', esc(c.slogan || c.nome))
    .replaceAll('__TEMA__', c.tema)
    .replace('__ROBOTS__', c.modo === 'real' ? '' : '<meta name="robots" content="noindex,nofollow">');
  const dir = path.join(root, c.slug);
  fs.mkdirSync(dir, { recursive: true });
  fs.writeFileSync(path.join(dir, 'index.html'), fill(tplSite));
  if (c.produto === 'agenda') { fs.mkdirSync(path.join(dir, 'painel'), { recursive: true }); fs.writeFileSync(path.join(dir, 'painel/index.html'), fill(tplPainel)); }
  else fs.rmSync(path.join(dir, 'painel'), { recursive: true, force: true });
  console.log('ok', c.slug, c.produto, c.modo);
}
