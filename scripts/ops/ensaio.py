# Ensaio: roda a migration dentro de BEGIN ... ROLLBACK no banco real e confere que nada ficou.
import json, sys, urllib.request
URL="https://api.supabase.com/v1/projects/tsidqofldtkkgexbmtor/database/query"
def q(sql):
    req=urllib.request.Request(URL,data=json.dumps({"query":sql}).encode(),method="POST",headers={"Content-Type":"application/json","Authorization":"Bearer x"})
    try:
        with urllib.request.urlopen(req,timeout=300) as r: return r.status, r.read().decode()
    except urllib.error.HTTPError as e: return e.code, e.read().decode()
sql=open(sys.argv[1],encoding="utf-8").read()
checa=sys.argv[2] if len(sys.argv)>2 else "select 1 as ok"
st,txt=q("select count(*) n, max(version) ult from supabase_migrations.schema_migrations"); print("antes:",st,txt)
st,txt=q(f"BEGIN;\n{sql}\n;\n{checa};\nROLLBACK;"); print("ensaio:",st,txt[:1500])
