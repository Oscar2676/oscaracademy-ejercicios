"""Recálculo independiente, Tomo3 REV01 (65 JPG), Python3+SymPy.
Transcripción manual; solo genera cuentas.json en esta carpeta.
Inducciones: se comprueba base y paso simbólico, además de ejemplos.
No se toma un muestreo como demostración universal de convergencia.
"""
import json
from pathlib import Path
import sympy as s

n,k=s.symbols('n k',integer=True,positive=True)
a1,b1,d,c=s.symbols('a1 b1 d c',real=True)
q=s.Symbol('q',real=True,nonzero=True)
eps,delta=s.symbols('eps delta',positive=True)
t=s.Symbol('t',nonnegative=True)
rows=[]

def check(lam,title,got,wanted,kind='cuenta'):
    if got==wanted:
        ok=True
    elif isinstance(wanted,(bool,s.logic.boolalg.BooleanAtom)):
        ok=bool(got)==bool(wanted)
    else:
        diff=s.powsimp(s.expand(got-wanted),force=True)
        ok=s.simplify(diff)==0
    rows.append(dict(lamina=lam,tipo=kind,cuenta=title,obtenido=str(got),
                     esperado=str(wanted),coincide=bool(ok)))

def eq(lam,title,left,right): check(lam,title,left,right,'identidad')
def chain(lam,title,values):
    for j in range(len(values)-1): eq(lam,title+f' · transición {j+1}',values[j],values[j+1])

R=s.Rational
for nn,value in enumerate([1,4,9,16],1):check(4,f'a{nn}=n²',s.Integer(nn)**2,value)
arith=[s.Integer(3)]
for j in range(3):arith.append(arith[-1]+2)
for j,value in enumerate([3,5,7,9]):
    check('5–8',f'Recurrencia a{j+1}',arith[j],value)
    check('5–8',f'Explícita a{j+1}',3+(s.Integer(j+1)-1)*2,value)
    if j:check('5–8',f'Paso desde a{j}',s.Integer(value)-arith[j-1],2)
an=a1+(n-1)*d
eq(9,'Base de inducción aritmética',an.subs(n,1),a1)
eq(10,'Sustituir hipótesis en a_n+d',an+d,a1+(n-1)*d+d)
eq(11,'Agrupar diferencias',a1+(n-1)*d+d,a1+n*d)
eq(11,'Identificar fórmula en n+1',a1+n*d,an.subs(n,n+1))
geo=[s.Integer(3)]
for j in range(3):geo.append(2*geo[-1])
for j,value in enumerate([3,6,12,24]):
    check('12–15',f'Recurrencia b{j+1}',geo[j],value)
    check('12–15',f'Explícita b{j+1}',3*s.Integer(2)**j,value)
eq(12,'Sustitución original b₂=2b₁=2·3',2*s.Integer(3),6)
bn=b1*q**(n-1)
eq(16,'Base geométrica q≠0',bn.subs(n,1),b1)
eq(17,'Sustituir hipótesis geométrica',q*bn,q*b1*q**(n-1))
eq(18,'Regla de potencias / índice siguiente',q*bn,bn.subs(n,n+1))
for qq in [0,1,-1,-2]:
    vals=[s.Integer(3)]
    for j in range(3):vals.append(qq*vals[-1])
    expected=([3,0,0,0] if qq==0 else [3*qq**j for j in range(4)])
    for j,v in enumerate(expected):check('12–18 / adicional',f'Razón {qq}, término {j+1}',vals[j],v)

for nn,term,total in [(1,3,3),(2,5,8),(3,7,15),(4,9,24)]:
    check('19–20',f'Tabla: a{nn}',3+(s.Integer(nn)-1)*2,term)
    check('19–20',f'Tabla: S{nn}',sum(arith[:nn]),total)
aa=s.Function('a');bb=s.Function('b')
for nn in [1,2,4]:
    left=s.summation(c*aa(k)+bb(k),(k,1,nn))
    right=c*s.summation(aa(k),(k,1,nn))+s.summation(bb(k),(k,1,nn))
    eq(21,f'Linealidad, {nn} términos simbólicos',left,right)
Sn=s.summation(a1+(k-1)*d,(k,1,n))
eq('22–23','Suma aritmética general',Sn,n*(a1+an)/2)
eq(22,'Pareja de posiciones k y n+1−k',
   an.subs(n,k)+an.subs(n,n+1-k),a1+an)
eq(23,'Duplicar suma',2*Sn,n*(a1+an))
eq(23,'Dividir por dos',n*(a1+an)/2,Sn)
Gn=b1*(1-q**n)/(1-q)
eq('24–26','Base suma geométrica, q≠1',Gn.subs(n,1),b1)
eq('24–26','Paso de suma geométrica',Gn.subs(n,n+1)-Gn,b1*q**n)
eq(25,'Restar S_n−qS_n',(1-q)*Gn,b1-b1*q**n)
eq(26,'Factorizar numerador', (b1-b1*q**n)/(1-q),Gn)
for nn in [1,4]:
    check('24–26','Razón1, n='+str(nn),sum([b1]*nn),nn*b1)
    check('24–26','Razón0, n='+str(nn),sum([b1]+[s.Integer(0)]*(nn-1)),b1)
check(27,'Barra inicial',s.Integer(3),3)
check(27,'Barra siguiente anunciada',s.Integer(3)+2,5)
check(28,'Barra inicial',s.Integer(2),2)
check(28,'Triplicar barra',s.Integer(2)*3,6)
for j,value in enumerate([5,8,11,14,17],1):
    check('29–31',f'Figura de a{j}',5+(s.Integer(j)-1)*3,value)
chain('30–31','Término décimo',[s.Integer(5)+(10-1)*3,5+s.Integer(9)*3,s.Integer(5)+27,s.Integer(32)])
chain('33–34','Suma de cuatro geométricos',[
    s.Integer(2)*(1-s.Integer(3)**4)/(1-3),
    s.Integer(2)*(1-81)/(-2),R(-160,-2),s.Integer(80)])
check('33–34','Verificación directa',sum(map(s.Integer,[2,6,18,54])),80)
for j,value in enumerate([20,22,24,26,28],1):
    check('35–38',f'Figura de asientos fila {j}',20+(s.Integer(j)-1)*2,value)
chain('36–37','Fila quince',[s.Integer(20)+(15-1)*2,s.Integer(20)+28,s.Integer(48)])
chain('37–38','Total quince filas',[
    s.Integer(15)*(20+48)/2,s.Integer(15)*68/2,s.Integer(510)])
check(38,'Verificación lista de quince filas',sum(20+(s.Integer(j)-1)*2 for j in range(1,16)),510)

for j,value in enumerate([1,R(1,2),R(1,3),R(1,4),R(1,5),R(1,6)],1):
    check(40,f'Figura 1/n, término {j}',1/s.Integer(j),value)
eq(40,'Distancia al cero',abs(1/n),1/n)
check(42,'Límite del recíproco',s.limit(1/n,n,s.oo),0,'límite')
# Parametrizar n>1/eps por n=1/eps+delta, delta>0, incluye todos los
# enteros que cumplen la desigualdad. La propiedad arquimediana asegura existencia.
dist=1/(1/eps+delta)
eq(41,'Margen ε−1/n bajo n>1/ε',eps-dist,eps**2*delta/(1+eps*delta))
check(41,'Margen estrictamente positivo',s.ask(s.Q.positive(s.factor(eps-dist))),True,'signo simbólico')
en=(3*n+1)/n
eq(43,'Separar cociente',en,3+1/n)
eq(44,'Distancia a3',abs(en-3),1/n)
check(44,'Límite a3',s.limit(en,n,s.oo),3,'límite')
for j,value in enumerate([4,R(7,2),R(10,3),R(13,4),R(16,5),R(19,6)],1):
    check('43–44',f'Figura término {j}',en.subs(n,j),value)
check(45,'2^n diverge a+∞',s.limit(2**n,n,s.oo),s.oo,'límite')
for j,value in enumerate([-1,1,-1,1,-1,1],1):
    check(45,f'Figura alternante b{j}',(-s.Integer(1))**j,value)
check(45,'Subsucesión par',(-s.Integer(1))**(2*k),1)
check(45,'Subsucesión impar',(-s.Integer(1))**(2*k+1),-1)
rr=s.Symbol('r',positive=True)
eq(46,'1+t=1/r con t=1/r−1',1+(1/rr-1),1/rr)
eq(48,'Base Bernoulli', (1+t)**1,1+t)
eq(49,'Expandir cota inductiva',(1+n*t)*(1+t),1+(n+1)*t+n*t*t)
check(49,'Término descartado nt²≥0',s.ask(s.Q.nonnegative(n*t*t)),True,'signo simbólico')
tp=s.Symbol('tp',positive=True)
eq(47,'Reescribir r^n usando r=1/(1+t)',(1/(1+tp))**n,1/(1+tp)**n)
# Con Bernoulli, la cota positiva es1/(1+nt). El siguiente cálculo controla
# cualquier ε y muestra el umbral que la lámina deja implícito.
threshold=(1/eps-1)/tp
margin=eps-1/(1+(threshold+delta)*tp)
eq('47 / umbral adicional','ε−cota con n>(1/ε−1)/t',margin,eps**2*tp*delta/(1+eps*tp*delta))
check('47 / umbral adicional','Margen positivo',s.ask(s.Q.positive(s.factor(margin))),True,'signo simbólico')
check(47,'La cota tiende a0',s.limit(1/(1+n*tp),n,s.oo),0,'límite')
for qq in [R(1,2),R(-1,2),s.Integer(0)]:
    check('47–50 / adicional',f'q^n→0, q={qq}',s.limit(qq**n,n,s.oo),0,'límite adicional')
    if qq==0:
        value=b1
    elif qq<0:
        # La rutina de límite continuo no siempre resuelve la potencia negativa.
        # Las dos paridades cubren todos los índices enteros de la sucesión.
        for parity in [0,1]:
            subseq=s.simplify(Gn.subs(q,qq).subs(n,2*k+parity))
            check(50,f'Suma q={qq}, paridad {parity}',s.limit(subseq,k,s.oo),b1/(1-qq),'límite adicional')
        continue
    else:
        value=s.limit(Gn.subs(q,qq),n,s.oo)
    check(50,f'Límite suma geométrica q={qq}',value,b1/(1-qq),'límite adicional')
eq('50 / justificación adicional','Si S converge, los términos son S_n−S_(n−1)',
   Gn-Gn.subs(n,n-1),b1*q**(n-1))
for j,value in [(0,2),(1,1),(2,R(1,2)),(3,R(1,4)),(4,R(1,8))]:
    check('51–53',f'Altura h{j} en metros',2*R(1,2)**j,value)
Dn=2+2*s.summation(2*R(1,2)**k,(k,1,n))
check('52 / adicional','Distancia después de un rebote completo',Dn.subs(n,1),4)
check('52 / adicional','Distancia después de dos rebotes completos',Dn.subs(n,2),5)
check('52–53','Límite distancia total',s.limit(Dn,n,s.oo),6,'límite')
chain('52–53','Serie de alturas y doble trayecto',[
    s.Integer(2)+2/(1-R(1,2)),s.Integer(2)+4,s.Integer(6)])
eq(55,'Factorizar saldo',s.Symbol('C')+s.Symbol('i')*s.Symbol('C'),(1+s.Symbol('i'))*s.Symbol('C'))
cn=1000*R(105,100)**n
check('54–55','Tasa de cinco por ciento',R(5,100),R(1,20))
eq(55,'Base de capital n=0',cn.subs(n,0),1000)
eq(55,'Satisfacer recurrencia capital',cn.subs(n,n+1),cn+R(5,100)*cn)
check('54–55 / adicional','Primer período no desarrollado en lámina',cn.subs(n,1),1050)
eq(57,'Distancia de4+2/n a4',abs(4+2/n-4),2/n)
marginA=eps-2/(2/eps+delta)
eq(57,'Umbral n>2/ε',marginA,eps**2*delta/(2+eps*delta))
check(57,'Margen positivo',s.ask(s.Q.positive(s.factor(marginA))),True,'signo simbólico')
check(58,'Límite ejercicio A',s.limit(4+2/n,n,s.oo),4,'límite')
check(60,'Ejercicio B: par',(-s.Integer(1))**(2*k)+2,3)
check(60,'Ejercicio B: impar',(-s.Integer(1))**(2*k+1)+2,1)
check(60,'Separación entre subsucesiones',abs(s.Integer(3)-1),2)
chain('62–63','Capital dos períodos',[
    1000*R(105,100)**2,1000*R(11025,10000),R(110250,100)])
check(63,'Verificar por recurrencia de dos períodos',s.Integer(1050)+R(5,100)*1050,R(2205,2))

bad=[r for r in rows if not r['coincide']]
assert not bad,bad
out=dict(pieza='E-0014-03',laminas_leidas=65,comprobaciones=len(rows),coinciden=len(rows),discrepancias=0,
         nota='Bases y pasos de inducción simbólicos; controles adicionales identificados. Las cotas ε se verifican por margen positivo, no por muestreo. Se revisaron manualmente unidades de asientos, metros y pesos. No certifica reproducción ni edición.',detalle=rows)
Path(__file__).with_name('cuentas.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:out[k] for k in ['comprobaciones','coinciden','discrepancias']}))
