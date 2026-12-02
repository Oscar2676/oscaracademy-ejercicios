import json,sys,re
sys.path.insert(0,'/home/claude/repaso/gen')
import patch
d,orig,out_path,titulo=sys.argv[1:5]
F=json.load(open('formulas.json'))
D=patch.Deck(d); out=[]; allf=set()
for k,sl in enumerate(D.slides,1):
    if sl.path in F: rows=[tuple(r) for r in F[sl.path]]
    else:
        ls=D.note_lines(sl)[6:]; rows=[]
        j=0
        while j+1<len(ls):
            if ls[j] and not ls[j].startswith(('http','Fuentes','Material')) and ls[j+2:j+3]==['']: rows.append((ls[j],ls[j+1])); j+=3
            else: j+=1
    for l,r in rows: allf.add(l)
    out.append(f'%% Lámina {k} · {D.title(sl)}\n'+'\n'.join(f'{l}\n% {r}' for l,r in rows))
X=patch.Deck(orig); A=[]
for sl in X.slides:
    ls=X.note_lines(sl); n=len(X.steps(sl)); A+=[ls[6+3*j] for j in range(n) if 6+3*j<len(ls)]
miss=[a for a in A if a not in allf]
print('fórmulas originales',len(A),'ausentes en la fuente',len(miss),miss[:10])
open(out_path,'w',encoding='utf8').write(f'% {titulo} · fuente de fórmulas (LaTeX) y su explicación, lámina por lámina.\n% Creado por Oscar Morales León asistido por IA.\n\n'+'\n\n'.join(out)+'\n')
