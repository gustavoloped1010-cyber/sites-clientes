# sites-clientes — RK Marketing Growth
Leia `PLAYBOOK.md` antes de qualquer ação de prospecção, mensagem ou venda; ele manda nas regras de preço, horários, limites e avisos.
- Gerar sites: `node _gerador/build.mjs [slug]` (configs em `_gerador/clientes/*.json`).
- Publicação: push na branch `main` → Vercel publica em https://sites-clientes-eight.vercel.app/<slug>/
- Banco (modo real): `_gerador/supabase.sql`.
