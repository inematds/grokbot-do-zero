#!/usr/bin/env python3
"""Depois do traduzir.py: copia do PT os campos estruturais (ids do mapa, peças, setas, passos do fluxo),
que não podem ser traduzidos. Uso: python3 restaura-ids.py . en es"""
import json,sys,glob,os
CHAVES={"pecas","acende","ligar","de","para","id","volta","col","lin"}
def anda(pt,tr):
    if isinstance(pt,dict) and isinstance(tr,dict):
        for k,v in pt.items():
            if k in CHAVES and k in tr: tr[k]=v
            elif k in tr: anda(v,tr[k])
    elif isinstance(pt,list) and isinstance(tr,list) and len(pt)==len(tr):
        for a,b in zip(pt,tr): anda(a,b)
raiz=sys.argv[1]
for lang in sys.argv[2:]:
    for f in sorted(glob.glob(f"{raiz}/conteudo/pt/**/*.json",recursive=True)):
        g=f.replace("/conteudo/pt/",f"/conteudo/{lang}/")
        if not os.path.exists(g): continue
        pt=json.load(open(f)); tr=json.load(open(g)); anda(pt,tr)
        json.dump(tr,open(g,"w"),ensure_ascii=False,indent=2)
    print(f"[{lang}] ids restaurados")
