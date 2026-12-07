import json,sys,random
slug=sys.argv[1]; p=sys.argv[2] if len(sys.argv)>2 else ''
d=json.load(open(f'/home/claude/sites-clientes/_gerador/clientes/{slug}.json'))
t=d['tema']; nota=('%.1f'%d['nota']).replace('.',',')
url=f"https://sites-clientes-eight.vercel.app/{slug}/"
quem={'pet':'os tutores escolhem o serviço e marcam o banho','tattoo':'os clientes marcam o orçamento ou a sessão','aula':'os alunos marcam a aula'}.get(t,'as clientes escolhem o serviço e marcam o horário')
if t in('barbearia','auto'): quem='os clientes escolhem o serviço e marcam o horário'
if 'podolog' in slug or 'podologa' in slug: quem='os pacientes escolhem o atendimento e marcam o horário'
if 'pilates' in slug: quem='os alunos marcam a aula experimental'
if 'massag' in slug or 'massot' in slug: quem='os clientes escolhem a massagem e marcam o horário'
abre=random.choice([f"Oi, {p}, tudo bem?" if p else "Oi, tudo bem?", f"Olá, {p}!" if p else "Olá!", f"Oi, {p}! Tudo certo?" if p else "Oi! Tudo certo?", ("Bom dia, tudo bem?" if __import__("datetime").datetime.now().hour<12 else "Boa tarde, tudo bem?") ])
eu=random.choice(["Aqui é o Gustavo, da RK Marketing Growth.","Sou o Gustavo, da RK Marketing Growth.","Gustavo aqui, da RK Marketing Growth."])
elogio=random.choice([f"Vi {d['nome']} no Google, nota {nota} com {d['avaliacoes']} avaliações, muito bom!",f"Encontrei {d['nome']} no Google ({nota} estrelas, {d['avaliacoes']} avaliações), parabéns pelo trabalho!",f"Achei {d['nome']} pesquisando no Google, {d['avaliacoes']} avaliações com nota {nota}, show!"])
nicho={'pet':'banho e tosa','auto':'lava-car','aula':('aula de música' if 'música' in d.get('categoria','').lower() else 'aulas particulares')}.get(t,d.get('categoria','').lower())
if 'podolog' in slug: nicho='podóloga'
if 'massag' in slug or 'massot' in slug: nicho='massagem'
cid=d.get('cidade','')
oferta=random.choice([f"Como vocês ainda não têm site, montei um de exemplo pra verem como ficaria: {url}",f"Notei que ainda não têm site e fiz uma demonstração pra vocês: {url}",f"Montei um site de exemplo pra vocês, já que ainda não têm um: {url}"])
como=random.choice([f"A ideia é simples: vocês aparecem melhor quando alguém procura {nicho} em {cid} no Google, e o cliente já cai direto no WhatsApp de vocês.",f"Ele ajuda quem procura {nicho} em {cid} no Google a achar vocês, ver serviços, horários e o mapa, e chamar no WhatsApp com um clique.",f"Serve pra passar mais confiança e aparecer no Google pra quem procura {nicho} em {cid}, com botão direto pro WhatsApp de vocês."])
risco=random.choice(["E vocês só pagam depois de ver o site no ar com as informações de vocês e aprovar.","Detalhe: só paga depois que o site estiver no ar e vocês aprovarem.","E sem risco: vocês só pagam se gostarem do site pronto."])
fim=random.choice(["O que acharam?","Me conta o que achou!","Dá uma olhada e me diz o que achou 😊"])
print(" ".join([abre,eu,elogio,oferta,como,risco,fim]))
