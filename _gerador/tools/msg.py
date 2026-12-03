import json,sys
slug=sys.argv[1]; nome_pessoa=sys.argv[2] if len(sys.argv)>2 else ''
d=json.load(open(f'/home/claude/sites-clientes/_gerador/clientes/{slug}.json'))
t=d['tema']; nota=str(d['nota']).replace('.',',')
if len(nota)==1: nota+=',0'
quem={'pet':'Os tutores já conseguem escolher o serviço e marcar o horário do banho','auto':'Os clientes já conseguem escolher o serviço e marcar o horário','barbearia':'Os clientes já conseguem escolher o serviço e marcar o horário','tattoo':'Os clientes já conseguem marcar o orçamento ou a sessão','aula':'Os alunos já conseguem marcar a aula'}.get(t,'As clientes já conseguem escolher o serviço e marcar o horário')
if t=='saude' and ('pilates' in slug): quem='Os alunos já conseguem marcar a aula experimental'
oi=f"Oi, {nome_pessoa}, tudo bem?" if nome_pessoa else "Oi, tudo bem?"
print(f"{oi} Aqui é o Gustavo, da RK Marketing Growth. Achei {d['nome']} no Google, nota {nota} com {d['avaliacoes']} avaliações, parabéns! Vi que vocês ainda não têm site, então tomei a liberdade de montar um pra vocês verem como ficaria: https://sites-clientes-eight.vercel.app/{slug}/ {quem} direto por ele, e tem um painel só de vocês pra ver a agenda e quanto entrou no mês. Me diz o que achou?")
