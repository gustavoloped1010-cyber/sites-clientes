import json,random,csv
src=open('/tmp/mk7.py').read()
exec(src.split('C="São José dos Pinhais"')[0])
exec(open('/tmp/mk.py').read().split('NAILS=')[1].split('BARB=')[0].join(['NAILS=','']) if False else '')
NAILS=[{"nome":"Esmaltação em gel","preco":60,"duracao":60},{"nome":"Alongamento em gel","preco":150,"duracao":120},{"nome":"Manutenção do alongamento","preco":100,"duracao":90},{"nome":"Manicure","preco":30,"duracao":40},{"nome":"Pedicure","preco":35,"duracao":40},{"nome":"Mão + pé","preco":60,"duracao":80}]
AUTO=[{"nome":"Lavagem simples","preco":60,"duracao":60},{"nome":"Lavagem completa (interna + externa)","preco":100,"duracao":120},{"nome":"Higienização interna","preco":250,"duracao":240},{"nome":"Polimento","preco":350,"duracao":300},{"nome":"Vitrificação","preco":800,"duracao":480,"descricao":"Avaliação no local."},{"nome":"Cristalização de vidros","preco":120,"duracao":90}]
BARB=[{"nome":"Corte","preco":40,"duracao":30},{"nome":"Barba","preco":30,"duracao":30},{"nome":"Corte + Barba","preco":65,"duracao":60},{"nome":"Pezinho / acabamento","preco":15,"duracao":15},{"nome":"Sobrancelha","preco":15,"duracao":15}]
POD=[{"nome":"Podologia completa","preco":90,"duracao":60},{"nome":"Tratamento de unha encravada","preco":120,"duracao":60},{"nome":"Remoção de calos e calosidades","preco":80,"duracao":45},{"nome":"Tratamento de micose (sessão)","preco":100,"duracao":45},{"nome":"Órtese / correção de unha","preco":150,"duracao":60},{"nome":"Reflexologia podal","preco":80,"duracao":40}]
C="Colombo"
L=[
("gesi-papa-podologia-colombo","Gesi Papa Podologia","Podologia","saude","Jardim Eucaliptos","R. dos Eucaliptos, 879 - Jd. Eucaliptos, Colombo - PR, 83408-485","0x94dce970115ec9d1:0x2d67be04b3c3b69a","5541999922206","",5.0,47,"quinta-feira08:00–18:00;sexta-feira08:00–18:00;sábado08:00–16:00;domingoFechado;segunda-feira13:00–18:00;terça-feira08:00–18:00;quarta-feira08:00–18:00","grass-cs/AABkmLf1pTGUvpWbZPOFkfUu1XXu2ykezSfz0hfg47pTDpJW_4tUGXKnV7XtAa_lEvbJSJb-nzwdqYRfY_oVk4AHbJnQvMbalcOlAdenKP6856IXQ0s1wExBZUgnV9iEvPU1714G2EtBOhSODi0Y","gesipapa","Nota 5,0 no Google. Agende sua podologia online, inclusive aos sábados.","Podologia no Jardim Eucaliptos, em Colombo.",POD),
("cinthia-simpson-podologia-colombo","Cinthia Simpson Podologia","Podologia","saude","Guaraituba","R. Carlos Francisco Prochaska, 46 - Guaraituba, Colombo - PR, 83407-370","0x94dce9bb589d4e4b:0x7f6ff80c0eeb4124","5541995782770","",5.0,53,"quinta-feira14:00–17:00;sexta-feira10:00–18:30;sábado16:30–19:30;domingoFechado;segunda-feira14:00–17:00;terça-feira10:00–17:00;quarta-feira10:00–18:30","grass-cs/AABkmLeuRfjvM3eqJ2yJFtu9Yh6RdQl09TtNPlinFDUImRxS69t8D1YxclxFy-9Pj2NY-pqJWbXNf1yDIDBQ-qdOwrxwoLOTJm3iltGSWIWohvFSLJdDPughuTwnJulIKmkibaB2s3oCR7ZW1QrL","cinthiasimpson","Nota 5,0 no Google. Agende sua podologia online.","Podologia no Guaraituba, em Colombo.",POD),
("podologa-rosilene-lara-colombo","Podóloga Rosilene Lara","Podologia","saude","São Gabriel","R. Honduras, 17 - São Gabriel, Colombo - PR, 83404-760","0x94dce62b17ed9715:0x5a74b84df8cd8c75","5541997682691","",4.9,36,"quinta-feira10:00–19:00;sexta-feira10:00–18:00;sábadoFechado;domingoFechado;segunda-feira10:00–19:00;terça-feira12:00–17:00;quarta-feira10:00–19:00","grass-cs/AABkmLcT3qse3MFENC0nkowwxZHJuxnbuO-spFw1pTjYoTBhcKJA9z-BIlNVOGKsYejHHQsfk3idRQTfdThVDVVIRwSyGmRaLygV2ESd8bg1c15foGQYvdTReO6Gd5ddXwRs_e0xIg1O","rosilenelara","Nota 4,9 no Google. Agende sua podologia online.","Podologia no São Gabriel, em Colombo.",POD),
]
rows=[]
for (slug,nome,cat,tema,bairro,end,pid,wa,ig,nota,av,hrs,img,user,slogan,sobre,svc) in L:
    d={"slug":slug,"nome":nome,"categoria":cat,"tema":tema,"produto":"agenda","modo":"demo","cidade":C,"bairro":bairro,"endereco":end,
       "maps_url":"https://www.google.com/maps/place/data=!4m2!3m1!1s"+pid,"whatsapp":wa,"instagram":ig,"nota":nota,"avaliacoes":av,"slogan":slogan,"sobre":sobre,
       "horarios":H(hrs),"intervalo_min":30,"servicos":svc,"fotos":[IMG+img+"=w1000-k-no"] if img else [],"precos_ilustrativos":True,
       "painel":{"usuario":user,"senha_demo":"demo%04d"%random.randint(1000,9999)}}
    json.dump(d,open(f"_gerador/clientes/{slug}.json","w"),ensure_ascii=False,indent=1)
    rows.append(["2026-12-03",C,nome,slug,wa,cat,nota,av,f"https://sites-clientes-eight.vercel.app/{slug}/","site_pronto","","enviar 1a mensagem",f"precos ilustrativos; painel {user}/{d['painel']['senha_demo']}"])
with open("crm/leads.csv","a",newline="") as f: csv.writer(f).writerows(rows)
print("ok")
