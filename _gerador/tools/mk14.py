import json,random,csv,re
exec(open('/tmp/mk7.py').read().split('C="São José dos Pinhais"')[0])
exec(open('/tmp/mk8.py').read().split('\n')[3])
DEF="segunda-feira09:00–18:00;terça-feira09:00–18:00;quarta-feira09:00–18:00;quinta-feira09:00–18:00;sexta-feira09:00–18:00;sábado09:00–13:00;domingoFechado"
C="Colombo"
L=[
("reinaldo-bahr-massagem-colombo","Reinaldo Bahr Massagem Terapêutica","Massoterapia","saude","Roça Grande","R. Manoel de Carvalho, 44 - Roça Grande, Colombo - PR, 83402-130","0x94dce7283a881fd1:0xf1d587e01d54d60e","5541995351931","",4.8,40,"quinta-feira09:00–20:00;sexta-feira09:00–20:00;sábado09:00–16:00;domingoFechado;segunda-feira09:00–20:00;terça-feira09:00–20:00;quarta-feira09:00–20:00","grass-cs/AABkmLcKCCpWXPioDK94jhI1uHmT0D2ow3ZmlnZLV6DeSR4KarEcekGYwIM8uVDqRBVmHNJ54Bb5hP35BJw5SGhYjjjVc8d4sLiXglfbmubJBu4U7Mge2M_VFDV30q1_PSJK5_2GxQOwrl8ssSA","reinaldo","Nota 4,8 no Google. Agende sua massagem online.","Massagem terapêutica na Roça Grande, em Colombo."),
("spatium-massagem-colombo","Spatium Massagem","Massoterapia","saude","São Dimas","R. Pres. Faria, 63 - Lj 4 - São Dimas, Colombo - PR, 83411-050","0x94dce949c2240ac9:0x62319e5c3c412b0e","5541984002203","spatium_massagem",5.0,73,"quinta-feira08:00–22:00;sexta-feira08:00–22:00;sábadoFechado;domingoFechado;segunda-feira08:00–22:00;terça-feira08:00–22:00;quarta-feira08:00–22:00","grass-cs/AABkmLfZ8IRXES6jZpDYT6S8Wbn758RMGN9E4D5VpTaSzvvDsBlHBbZv2FmwevMOA_h0vCZ3o8lZxG4Lv09pUkj8MAuG_axyPRjVkTRzsMAOXwKwjLqv9DA9tkBuOZgrTCuWIycjvvxjEgWTAv8","spatium","Nota 5,0 no Google. Agende sua massagem online, até as 22h.","Centro de massagem no São Dimas, em Colombo."),
("vieira-massoterapeuta-shiatsu-colombo","Vieira Massoterapeuta Shiatsu","Massoterapia","saude","Osasco","R. Albino Wanke, 435 - Osasco, Colombo - PR, 83403-280","0x94dce71a7ec27073:0x404dcb2d0861ea","5541998368423","",5.0,57,DEF,"grass-cs/AABkmLfDD7zVsMnOEyqMqGns5wCgbnqCQQzq_wcA8bgv9OSGAdaMxgbyFcpbynnM4lmgvXbVh1sWS7Z4bj1Cgs-NBjZLs2e_cPK9LOWB2B4eN9fhUSsf2IEShss5375DUiDa_AY9ZsGmQQ","vieira","Nota 5,0 no Google. Agende seu shiatsu ou massagem online.","Shiatsu e massoterapia no Osasco, em Colombo."),
("studio-massoterapia-beleza-colombo","Studio Massoterapia & Beleza","Massoterapia","saude","São Gabriel","R. Felício Kania, 96 - loja 1 - São Gabriel, Colombo - PR, 83406-210","0x94dce990f227e383:0x722230629847c161","5541998191384","",5.0,58,DEF,"grass-cs/AABkmLdEHDCWq-wZO6YlKYVOlUrznbieLTOoxxlR9F3EvYcKpLCxVWBVchyydPO9PLGg3mbs32Q8_WozKABm7TiO3Ats4sV7afdFLnOFSxzRNDV_Fz7Taad399xIqkD2_CeK61HY2KGmIw","studio","Nota 5,0 no Google. Agende sua massagem online.","Massoterapia e beleza no São Gabriel, em Colombo."),
("espaco-cris-saude-colombo","Espaço Cris Saúde e Bem Estar","Massoterapia","saude","Osasco","R. Odonis Bighi, 53 - Osasco, Colombo - PR, 83402-700","0x94dce86327d4e5e3:0x7dbafd79ab6f3ca7","5541991127696","espacocris_saude",5.0,35,"quinta-feira08:00–19:00;sexta-feira08:00–19:00;sábado08:00–19:00;domingoFechado;segunda-feira08:00–19:00;terça-feira08:00–19:00;quarta-feira08:00–19:00","grass-cs/AABkmLf3AXtCKeM03ezgmF6eRwo1s9pIJ1NPjU-G7Eifcs78MeiDyLCGR9nAUt0zhb6VoWI3BY_yuJn388ivR-MqJsUxs1LigFG3MxizipY6xuL95lsUuWBONaz6wWPx6aD3Gay95ioT","espacocris","Nota 5,0 no Google. Agende sua massagem online.","Massoterapia no Osasco, em Colombo."),
]
rows=[]
for (slug,nome,cat,tema,bairro,end,pid,wa,ig,nota,av,hrs,img,user,slogan,sobre) in L:
    d={"slug":slug,"nome":nome,"categoria":cat,"tema":tema,"produto":"agenda","modo":"demo","cidade":C,"bairro":bairro,"endereco":end,
       "maps_url":"https://www.google.com/maps/place/data=!4m2!3m1!1s"+pid,"whatsapp":wa,"instagram":ig,"nota":nota,"avaliacoes":av,"slogan":slogan,"sobre":sobre,
       "horarios":H(hrs),"intervalo_min":30,"servicos":MAS,"fotos":[IMG+img+"=w1000-k-no"] if img else [],"precos_ilustrativos":True,
       "painel":{"usuario":user,"senha_demo":"demo%04d"%random.randint(1000,9999)}}
    json.dump(d,open(f"_gerador/clientes/{slug}.json","w"),ensure_ascii=False,indent=1)
    rows.append(["2026-12-03",C,nome,slug,wa,cat,nota,av,f"https://sites-clientes-eight.vercel.app/{slug}/","site_pronto","","enviar 1a mensagem",f"precos ilustrativos; painel {user}/{d['painel']['senha_demo']}"])
with open("crm/leads.csv","a",newline="") as f: csv.writer(f).writerows(rows)
print("ok")
