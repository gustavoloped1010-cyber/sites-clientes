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
oferta=random.choice([f"Como vocês ainda não têm site, montei um de exemplo pra verem como ficaria: {url}",f"Notei que ainda não têm site e fiz uma demonstração pra vocês: {url}",f"Montei um site de exemplo pra vocês, já que ainda não têm um: {url}"])
como=random.choice([f"Por ele {quem} na hora, e vocês têm um painel pra ver a agenda e o faturamento.",f"Nele {quem} direto, sem precisar chamar no WhatsApp, e tem um painel só de vocês com a agenda.",f"É simples: {quem} por ali mesmo, e vocês acompanham tudo num painel."])
fim=random.choice(["O que acharam?","Me conta o que achou!","Dá uma olhada e me diz o que achou 😊"])
print(" ".join([abre,eu,elogio,oferta,como,fim]))
