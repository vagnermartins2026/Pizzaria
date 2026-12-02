# Procura textos em todos os arquivos JS do site publicado (seguindo os imports a partir de /login).
import re,sys,urllib.request
B=sys.argv[1]; textos=sys.argv[2:]
def get(u):
    r=urllib.request.Request(B+u,headers={"User-Agent":"Mozilla/5.0"})
    return urllib.request.urlopen(r,timeout=30).read().decode('utf8','ignore')
h=get('/login'); fila=set(re.findall(r'/assets/[\w.-]+\.js',h)); vistos=set(); achou={t:[] for t in textos}
while fila:
    u=fila.pop()
    if u in vistos: continue
    vistos.add(u)
    try: t=get(u)
    except Exception: continue
    for x in textos:
        if x in t: achou[x].append(u)
    for m in re.findall(r'(?:/assets/|\./)([\w.-]+\.js)',t): fila.add('/assets/'+m)
print(len(vistos),'arquivos;',{k:len(v) for k,v in achou.items()})
