import csv,sys
slug,status,ts,prox=sys.argv[1:5]
p='/home/claude/sites-clientes/crm/leads.csv'
rows=list(csv.reader(open(p)))
for r in rows[1:]:
    if r[3]==slug: r[9]=status; r[10]=ts; r[11]=prox
csv.writer(open(p,'w',newline='')).writerows(rows)
