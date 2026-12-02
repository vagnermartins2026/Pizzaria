# Assinatura do resultado do motor do CRM da loja com mais vendas (para comparar antes e depois de uma migração).
import sys,json,urllib.request
def run(s):
  r=urllib.request.Request("https://api.supabase.com/v1/projects/tsidqofldtkkgexbmtor/database/query",data=json.dumps({"query":s}).encode(),method="POST",headers={"Content-Type":"application/json","Authorization":"Bearer x"})
  try: return urllib.request.urlopen(r,timeout=300).read().decode()
  except urllib.error.HTTPError as e: return e.read().decode()
Q="""with l as (select user_id from public.sales group by user_id order by count(*) desc limit 1)
select count(*) n, md5(string_agg(row_to_json(o)::text, ',' order by row_to_json(o)::text)) h
from l, public.crm_oportunidades_calcular(l.user_id, (now() at time zone 'America/Sao_Paulo')::date) o"""
if len(sys.argv)>1:
  sql=open(sys.argv[1]).read()
  print("com a migração (desfeita):",run(f"BEGIN;\n{sql}\n;\n{Q};\nROLLBACK;")[:400])
else:
  print("agora:",run(Q)[:400])
