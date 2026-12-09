import json,sys,random,datetime
slug=sys.argv[1]; p=sys.argv[2] if len(sys.argv)>2 else ''
import os,csv
jf=f'/home/claude/sites-clientes/_gerador/clientes/{slug}.json'
if os.path.exists(jf): d=json.load(open(jf))
else:
    r=[x for x in csv.DictReader(open('/home/claude/sites-clientes/crm/leads.csv')) if x['slug']==slug][0]
    cat0=r['categoria'].lower()
    tm='auto' if 'automotiva' in cat0 or 'lava' in cat0 else ('pet' if 'tosa' in cat0 or 'pet' in cat0 else ('aula' if 'escola' in cat0 or 'aula' in cat0 else 'outro'))
    d={'tema':tm,'nota':float(r['nota']),'avaliacoes':r['avaliacoes'],'cidade':r['cidade'],'nome':r['nome'],'categoria':r['categoria']}
t=d['tema']; nota=('%.1f'%d['nota']).replace('.',','); av=d['avaliacoes']; cid=d.get('cidade',''); nome=d['nome']
cat=d.get('categoria','').lower()
if t=='pet': nicho,obj='pet shops e banho e tosa','encher a agenda de banho e tosa'
elif t=='auto': nicho,obj='lava-cars e estéticas automotivas','trazer mais carros pra lavagem, polimento e higienização'
elif t=='aula': nicho,obj=('escolas de música','trazer novos alunos') if 'música' in cat else ('professores e escolas','trazer novos alunos')
elif 'podolog' in slug: nicho,obj='podólogas e clínicas de podologia','trazer novos pacientes'
elif 'massag' in slug or 'massot' in slug: nicho,obj='espaços de massagem','encher a agenda de atendimentos'
elif 'clínica de estética' in cat: nicho,obj='clínicas de estética','lotar a agenda de procedimentos'
else: nicho,obj=f'negócios de {cat}','trazer mais clientes'
h=datetime.datetime.now().hour
oi=random.choice([("Bom dia" if h<12 else "Boa tarde")+(f", {p}" if p else "")+", tudo bem?", f"Oi{', '+p if p else ''}, tudo certo?", f"Olá{', '+p if p else ''}! Tudo bem?"])
eu=random.choice(["Aqui é o Gustavo, da RK Marketing Growth.","Sou o Gustavo, da RK Marketing Growth.","Gustavo aqui, da RK Marketing Growth."])
el=random.choice([f"Vi {nome} no Google, {nota} com {av} avaliações, dá pra ver que o atendimento é muito bom!",f"Encontrei {nome} no Google ({nota} estrelas e {av} avaliações), parabéns pelo trabalho!",f"Achei {nome} pesquisando no Google: nota {nota} com {av} avaliações, isso é raro!"])
of=random.choice([f"Eu ajudo {nicho} a {obj} com anúncios no Instagram, Facebook e Google: a gente cria os vídeos e as artes, cuida das campanhas, e o cliente chega direto no WhatsApp de vocês.",f"Trabalho com anúncios pra {nicho}, pra {obj}. A gente produz os vídeos e artes todo mês e cuida de tudo no Instagram, Facebook e Google, com o cliente caindo direto no WhatsApp."])
fim=random.choice([f"Posso te mostrar rapidinho como funcionaria pra {nome}?",f"Faz sentido eu te explicar como seria pra {nome}?",f"Topa que eu te mostre como funcionaria aí na {nome}?"])
print(" ".join([oi,eu,el,of,fim]))
