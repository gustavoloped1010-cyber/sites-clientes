import os
import json,random,csv,re
exec(open('/tmp/mk7.py').read().split('C="São José dos Pinhais"')[0])
exec(open('/tmp/mk8.py').read().split('\n')[3])
DEF="segunda-feira09:00–18:00;terça-feira09:00–18:00;quarta-feira09:00–18:00;quinta-feira09:00–18:00;sexta-feira09:00–18:00;sábado09:00–13:00;domingoFechado"
C=os.environ.get("C","Itajaí")
CAB=[{"nome":"Corte feminino","preco":80,"duracao":60},{"nome":"Escova","preco":60,"duracao":45},{"nome":"Coloração (raiz)","preco":120,"duracao":90},{"nome":"Mechas / luzes","preco":350,"duracao":240,"descricao":"Avaliação no salão."},{"nome":"Progressiva / alisamento","preco":250,"duracao":180},{"nome":"Hidratação","preco":70,"duracao":45}]
DEP=[{"nome":"Depilação perna inteira (cera)","preco":60,"duracao":40},{"nome":"Depilação virilha completa","preco":50,"duracao":30},{"nome":"Depilação axila","preco":20,"duracao":15},{"nome":"Buço / rosto","preco":20,"duracao":15},{"nome":"Pacote perna + virilha + axila","preco":110,"duracao":75},{"nome":"Depilação masculina (costas/peito)","preco":60,"duracao":40}]
TAT=[{"nome":"Orçamento / avaliação","preco":0,"duracao":30,"descricao":"Traga sua ideia ou referência."},{"nome":"Tatuagem pequena (até 5 cm)","preco":200,"duracao":60},{"nome":"Tatuagem média","preco":450,"duracao":180},{"nome":"Sessão (projeto grande)","preco":700,"duracao":300},{"nome":"Retoque","preco":100,"duracao":60},{"nome":"Piercing (com joia básica)","preco":80,"duracao":30}]
AUTO=[{"nome":"Lavagem simples","preco":60,"duracao":60},{"nome":"Lavagem completa (interna + externa)","preco":100,"duracao":120},{"nome":"Higienização interna","preco":250,"duracao":240},{"nome":"Polimento","preco":350,"duracao":300},{"nome":"Vitrificação","preco":800,"duracao":480,"descricao":"Avaliação no local."},{"nome":"Cristalização de vidros","preco":120,"duracao":90}]
G='grass-cs/'
DEP=[{"nome":"Depilação perna inteira (cera)","preco":60,"duracao":40},{"nome":"Depilação virilha completa","preco":50,"duracao":30},{"nome":"Depilação axila","preco":20,"duracao":15},{"nome":"Buço / rosto","preco":20,"duracao":15},{"nome":"Pacote perna + virilha + axila","preco":110,"duracao":75},{"nome":"Depilação masculina (costas/peito)","preco":60,"duracao":40}]
POD=[{"nome":"Podologia completa","preco":90,"duracao":60},{"nome":"Tratamento de unha encravada","preco":120,"duracao":60},{"nome":"Remoção de calos e calosidades","preco":80,"duracao":45},{"nome":"Tratamento de micose (sessão)","preco":100,"duracao":45},{"nome":"Órtese / correção de unha","preco":150,"duracao":60},{"nome":"Reflexologia podal","preco":80,"duracao":40}]
MAS=[{"nome":"Massagem relaxante","preco":120,"duracao":60},{"nome":"Drenagem linfática","preco":130,"duracao":60},{"nome":"Massagem modeladora","preco":130,"duracao":60},{"nome":"Massagem terapêutica","preco":140,"duracao":60},{"nome":"Pedras quentes","preco":150,"duracao":75},{"nome":"Pacote 10 sessões de drenagem","preco":1100,"duracao":60,"descricao":"Valor por pacote."}]
PET=[{"nome":"Banho (porte pequeno)","preco":50,"duracao":60},{"nome":"Banho (porte médio)","preco":65,"duracao":75},{"nome":"Banho (porte grande)","preco":85,"duracao":90},{"nome":"Banho e tosa higiênica","preco":70,"duracao":90},{"nome":"Banho e tosa completa","preco":95,"duracao":120},{"nome":"Hidratação","preco":30,"duracao":20,"descricao":"Adicional ao banho."}]
G='grass-cs/'

import urllib.parse
L=[l.split('|') for l in open('/tmp/cand.txt').read().strip().split('\n')]
MUS=[{"nome":"Aula experimental","preco":0,"duracao":30,"descricao":"Conheça a escola e o professor."},{"nome":"Violão / guitarra (mensal, 1x por semana)","preco":180,"duracao":60},{"nome":"Teclado / piano (mensal, 1x por semana)","preco":190,"duracao":60},{"nome":"Bateria (mensal, 1x por semana)","preco":200,"duracao":60},{"nome":"Canto (mensal, 1x por semana)","preco":190,"duracao":60},{"nome":"Aula avulsa","preco":60,"duracao":60}]
rows=[]
for (slug,nome,cat,tema,bairro,end,pid,wa,ig,nota,av,hrs,img) in L:
    if os.path.exists(f"_gerador/clientes/{slug}.json"): continue
    svc={'pet':PET,'auto':AUTO,'aula':MUS}.get(tema, POD if 'podo' in slug else MAS)
    if tema=='pet': slogan=f"Nota {nota.replace('.',',')} no Google. Agende o banho do seu pet pelo WhatsApp."
    elif 'podo' in slug: slogan=f"Nota {nota.replace('.',',')} no Google. Agende sua podologia pelo WhatsApp."
    elif tema=='auto': slogan=f"Nota {nota.replace('.',',')} no Google. Agende a lavagem do seu carro pelo WhatsApp."
    elif tema=='aula': slogan=f"Nota {nota.replace('.',',')} no Google. Marque sua aula experimental pelo WhatsApp."
    else: slogan=f"Nota {nota.replace('.',',')} no Google. Agende sua massagem pelo WhatsApp."
    sobre=f"{cat} no bairro {bairro}, em {C}."
    d={"slug":slug,"nome":nome,"categoria":cat,"tema":tema,"produto":"site","modo":"demo","cidade":C,"bairro":bairro,"endereco":end,
       "maps_url":"https://www.google.com/maps/place/data=!4m2!3m1!1s"+pid,"whatsapp":wa,"instagram":ig,"nota":float(nota),"avaliacoes":int(av),"slogan":slogan,"sobre":sobre,
       "horarios":H(hrs),"intervalo_min":30,"servicos":svc,"fotos":[IMG+img+"=w1000-k-no"] if img else [],"precos_ilustrativos":True}
    json.dump(d,open(f"_gerador/clientes/{slug}.json","w"),ensure_ascii=False,indent=1)
    rows.append(["2026-12-07",C,nome,slug,wa,cat,nota,av,f"https://sites-clientes-eight.vercel.app/{slug}/","site_pronto","","enviar 1a mensagem","site estático (teste 07/12); precos ilustrativos"])
    print(slug)
with open("crm/leads.csv","a",newline="") as f: csv.writer(f).writerows(rows)
