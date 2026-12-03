from math import factorial,comb,prod
from itertools import permutations,product,combinations
from pathlib import Path
import json
checks=[]
def ck(l,label,a,b):
 checks.append(dict(lamina=l,cuenta=label,obtenido=str(a),esperado=str(b),coincide=a==b))
ck('2-7','3 colores por 2 tallas',len(list(product('ABC','12'))),6)
ck('3','4 por 3 por 2',4*3*2,24)
ck('4','suma disjunta',3+2,5)
ck('5','inclusion exclusion',3+2-1,4)
ck('8,11','palabras con repeticion',len(list(product('ABC',repeat=2))),9)
ck('8','palabras sin repeticion',len(list(permutations('ABC',2))),6)
ck('10','variaciones 5,3',len(list(permutations(range(5),3))),60)
ck('10','20 por 3',20*3,60)
ck('12','permutaciones ABC',len(list(permutations('ABC'))),6)
ck('12,22','permutacion vacia',len(list(permutations([]))),1)
ck('13-14','AAB distintas',len(set(permutations('AAB'))),3)
ck('13','etiquetadas',factorial(3),6)
ck('13','intercambios A',factorial(2),2)
ck('14','6 entre 2',6//2,3)
ck('15','AAABB distintas',len(set(permutations('AAABB'))),10)
ck('15','factoriales',factorial(5)//(factorial(3)*factorial(2)),10)
ck('15','5 por 4 entre 2',5*4//2,10)
ps=list(permutations('ABC'));reps={min(p[i:]+p[:i] for i in range(3)) for p in ps}
ck('16','clases por giros',len(reps),2)
ck('16','3 factorial entre 3',factorial(3)//3,2)
ck('16','circulo n=1',factorial(0),1)
for n in range(8):
 for r in range(n+1):
  ck('9,18','V y C por enumeracion n=%d r=%d'%(n,r),len(list(permutations(range(n),r))),factorial(n)//factorial(n-r))
  ck('18,22,25','C por enumeracion n=%d r=%d'%(n,r),len(list(combinations(range(n),r))),comb(n,r))
  ck('25','complemento n=%d r=%d'%(n,r),comb(n,r),comb(n,n-r))
for n in range(1,7):
 for r in range(1,n+1):ck('26','Stifel n=%d r=%d'%(n,r),comb(n,r-1)+comb(n,r),comb(n+1,r))
for n in range(6):
 row=[comb(n,r) for r in range(n+1)]
 ck('27','fila '+str(n),row,[[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1],[1,5,10,10,5,1]][n])
 ck('29','suma fila '+str(n),sum(row),2**n)
for l,n,r,v in [('19-20',6,2,15),('21',5,2,10),('24,33',6,4,15),('25',8,3,56),('31',6,3,20),('32',10,5,252),('34',3,2,3)]:ck(l,'C(%d,%d)'%(n,r),comb(n,r),v)
ck('19','6!/(2!4!)',factorial(6)//(factorial(2)*factorial(4)),15)
ck('20','30 entre 2',30//2,15)
ck('22','0 sobre 0',comb(0,0),1)
ck('23','estrellas (2,1,1)',2+1+1,4)
ck('24','simbolos 4+3-1',4+3-1,6)
ck('30','suma explicita',1+4+6+4+1,16)
ck('30','2 potencia 4',2**4,16)
ck('31','6 por 5 por 4',6*5*4,120)
ck('31','120 entre 6',120//6,20)
ck('32','producto numerador',10*9*8*7*6,30240)
ck('32','producto denominador',5*4*3*2*1,120)
ck('32','cociente',30240//120,252)
ck('33','repartos no negativos',len([p for p in product(range(5),repeat=3) if sum(p)==4]),15)
ck('34','repartos positivos',len([p for p in product(range(1,5),repeat=3) if sum(p)==4]),3)
ck('34','reservar tres',4-3,1)
ck('34','bijeccion positiva',sorted(tuple(x-1 for x in p) for p in product(range(1,5),repeat=3) if sum(p)==4),sorted(p for p in product(range(2),repeat=3) if sum(p)==1))
for n,r in [(1,0),(1,3),(3,0),(3,4),(0,0),(0,2)]:
 count=len([p for p in product(range(r+1),repeat=n) if sum(p)==r])
 expected=comb(n+r-1,r) if n>=1 else int(r==0)
 ck('24','repeticion n=%d r=%d'%(n,r),count,expected)
out=dict(total=len(checks),coinciden=sum(c['coincide'] for c in checks),discrepancias=sum(not c['coincide'] for c in checks),comprobaciones=checks)
assert out['discrepancias']==0,out
Path(__file__).with_name('cuentas.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print({k:out[k] for k in ['total','coinciden','discrepancias']})
