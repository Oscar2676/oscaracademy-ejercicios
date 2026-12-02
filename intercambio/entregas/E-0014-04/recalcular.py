"""Recálculo independiente de82 JPG: factorial, binomio, potencias y radicales.
Transcripción manual, Python3+SymPy. Escribe cuentas.json en esta carpeta.
Raíces impares negativas: real_root, nunca la rama compleja de Pow.
Las identidades racionales de exponentes usan base positiva; no se extienden
por simplificación forzada a bases negativas.
"""
from pathlib import Path
import itertools as it
import math
import json
import sympy as s

x,a,b=s.symbols('x a b',real=True)
n,r=s.symbols('n r',integer=True,positive=True)
m=s.Symbol('m',integer=True,positive=True)
A=s.Symbol('A',positive=True)
P,Q=s.symbols('P Q',nonnegative=True)
T=s.Symbol('T',positive=True)
rows=[]

def check(lam,title,got,wanted,kind='cuenta'):
    if got==wanted:ok=True
    elif isinstance(got,(set,list,tuple,dict)) or isinstance(wanted,(set,list,tuple,dict)):
        ok=got==wanted
    elif isinstance(wanted,(bool,s.logic.boolalg.BooleanAtom)):
        ok=bool(got)==bool(wanted)
    else:ok=s.simplify(s.powsimp(got-wanted))==0
    rows.append(dict(lamina=lam,tipo=kind,cuenta=title,obtenido=str(got),
                     esperado=str(wanted),coincide=bool(ok)))
def eq(lam,title,left,right):check(lam,title,left,right,'identidad')
def chain(lam,title,vals):
    for j in range(len(vals)-1):eq(lam,title+f' · transición{j+1}',vals[j],vals[j+1])
F=s.factorial
C=s.binomial
R=s.Rational

perms=[''.join(p) for p in it.permutations('ABC')]
check(4,'Lista de ordenaciones',sorted(perms),['ABC','ACB','BAC','BCA','CAB','CBA'],'enumeración')
check(4,'Conteo3·2·1',s.Integer(3)*2*1,len(perms))
for head in 'ABC':check(4,'Fila inicial '+head,len([p for p in perms if p[0]==head]),2,'enumeración')
chain('5–6','Factorial cuatro',[F(4),s.Integer(4)*3*2*1,s.Integer(24)])
check(6,'Producto vacío',s.prod([]),1)
check(6,'0!',F(0),1)
eq(7,'Recurrencia factorial n≥1',F(n),n*F(n-1))
chain('7–8','Cociente6!/4!',[F(6)/F(4),6*5*F(4)/F(4),s.Integer(6)*5,s.Integer(30)])
pairs=[''.join(p) for p in it.combinations('ABCD',2)]
check(9,'Pares sin orden',pairs,['AB','AC','AD','BC','BD','CD'],'enumeración')
check(9,'Elecciones ordenadas',len(list(it.permutations('ABCD',2))),12,'enumeración')
for pair in pairs:check('9–10','Dos órdenes de '+pair,len(list(it.permutations(pair))),2,'enumeración')
check(10,'Dividir repeticiones',s.Integer(12)/F(2),6)
eq('11–12','Variaciones divididas por r!', F(n)/F(n-r)/F(r),F(n)/(F(r)*F(n-r)))
eq(13,'Combinatorio simétrico',C(n,r).rewrite(F),C(n,n-r).rewrite(F))
eq(13,'Extremo vacío',C(n,0),1)
eq(13,'Extremo completo',C(n,n),1)
eq(14,'Pascal,1≤r≤n',C(n,r).rewrite(F)+C(n,r-1).rewrite(F),C(n+1,r).rewrite(F))
# Casos de dominio, incluidos los extremos vacíos, comprobados por enumeración.
# No se declaran demostración de la fórmula por muestreo: la prueba por clases
# de r! ordenaciones se leyó y se cotejó también con la fuente MIT.
for nn,rr in [(0,0),(4,0),(4,2),(4,4),(5,2)]:
    ordered=len(list(it.permutations(range(nn),rr)))
    grouped=len(list(it.combinations(range(nn),rr)))
    check('11–14 / adicional',f'V({nn},{rr})',ordered,F(nn)/F(nn-rr),'enumeración')
    check('11–14 / adicional',f'C({nn},{rr})',grouped,F(nn)/(F(rr)*F(nn-rr)),'enumeración')
chain('16–17','Factorial5!/3!',[F(5)/F(3),5*4*F(3)/F(3),s.Integer(5)*4,s.Integer(20)])
chain('19–20','Elegir2 de5',[C(5,2),F(5)/(F(2)*F(3)),R(5*4,2*1),s.Integer(10)])
chain('22–23','Exposición4 estudiantes',[F(4),s.Integer(4)*3*2*1,s.Integer(24)])
check(23,'Enumeración exposición',len(list(it.permutations(range(4)))),24,'enumeración')

chain('25–26','Cuadrado de binomio',[(a+b)**2,(a+b)*(a+b),a*a+a*b+b*a+b*b,a*a+2*a*b+b*b])
for title,expr,expected in [('a²',a*a,9),('ab',a*b,6),('ba',b*a,6),('b²',b*b,4)]:
    check('25–28','Región '+title,expr.subs({a:3,b:2}),expected)
chain('27–28','Área total numérica',[(s.Integer(3)+2)**2,s.Integer(5)**2,s.Integer(25)])
chain(28,'Suma por tipos',[s.Integer(3)**2+2*3*2+s.Integer(2)**2,s.Integer(9)+12+4,s.Integer(25)])
words=[''.join(p) for p in it.product('ab',repeat=3)]
for count,expected in [(0,['aaa']),(1,['aab','aba','baa']),(2,['abb','bab','bba']),(3,['bbb'])]:
    check('29–30',f'Elecciones con{count} b',sorted(w for w in words if w.count('b')==count),expected,'enumeración')
eq(29,'Tres términos de una b',a*a*b+a*b*a+b*a*a,3*a*a*b)
eq(30,'Tres términos de dos b',a*b*b+b*a*b+b*b*a,3*a*b*b)
eq(30,'Cubo', (a+b)**3,a**3+3*a*a*b+3*a*b*b+b**3)
for nn,expected in [(1,[1,1]),(2,[1,2,1]),(3,[1,3,3,1]),(4,[1,4,6,4,1])]:
    check('31–32','Fila de Pascal '+str(nn),[C(nn,j) for j in range(nn+1)],list(map(s.Integer,expected)),'coeficientes')
check(31,'Interior1+2',s.Integer(1)+2,3)
check(31,'Interior2+1',s.Integer(2)+1,3)
for nn in [1,2,3,4]:
    # Se separan los extremos como en la pieza: ningún0^0 evaluado.
    middle=sum(C(nn,j)*a**(nn-j)*b**j for j in range(1,nn))
    eq(33,'Binomio, n='+str(nn),(a+b)**nn,a**nn+middle+b**nn)
    middleminus=sum(C(nn,j)*a**(nn-j)*(-b)**j for j in range(1,nn))
    eq(34,'Diferencia, n='+str(nn),(a-b)**nn,a**nn+middleminus+(-b)**nn)
eq(34,'Signo del término',(-b)**r,(-1)**r*b**r)
eq(35,'Sustituir2x y1',(2*x+1)**3,8*x**3+12*x*x+6*x+1)
chain(37,'Ejercicio cuadrado',[(x+3)**2,x*x+2*x*3+3**2,x*x+6*x+9])
chain('39–40','Término de grado2',[C(3,1)*x*x*2,s.Integer(3)*2*x*x,6*x*x])
check(40,'Coeficiente solicitado',s.expand((x+2)**3).coeff(x,2),6,'coeficiente')
chain('42–43','Área patio',[(s.Integer(10)+1)**2,s.Integer(10)**2+2*10*1+s.Integer(1)**2,s.Integer(100)+20+1,s.Integer(121)])
check('41–43','Lado nuevo',s.Integer(10)+1,11)
check('41–43','Área antigua',s.Integer(10)**2,100)
check('41–43','Dos franjas',2*s.Integer(10)*1,20)
check('41–43','Esquina',s.Integer(1)**2,1)
check('42–43','Incremento área',s.Integer(121)-100,21)

chain(45,'Producto potencias',[s.Integer(2)**3*2**2,(s.Integer(2)*2*2)*(s.Integer(2)*2),s.Integer(2)**5])
eq(46,'Ley positiva entera a real',a**m*a**n,a**(m+n))
az=s.Symbol('az',real=True,nonzero=True)
eq(47,'Autocociente de potencia no nula',az**n/az**n,1)
eq(47,'Exponente cero de base no nula',az**0,1)
eq(48,'Exponente negativo',az**(-n),1/az**n)
eq(49,'Potencia de potencia, índices positivos enteros',(a**m)**n,a**(m*n))
eq(50,'Potencia de producto, índice positivo entero',(a*b)**n,a**n*b**n)
check(51,'Raíz principal49',s.sqrt(49),7)
check(51,'Raíz cúbica real−8',s.real_root(-8,3),-2)
eq(51,'Raíz de cuadrado real',s.sqrt(x*x),abs(x))
chain(52,'Extraer cuadrado',[s.sqrt(72),s.sqrt(36*2),6*s.sqrt(2)])
chain('53–54','Exponente racional2/3',[s.Integer(8)**R(2,3),s.real_root(8,3)**2,s.Integer(2)**2,s.Integer(4)])
chain(55,'Producto racional numérico',[s.Integer(8)**R(2,3)*s.Integer(8)**R(1,3),s.Integer(4)*2,s.Integer(8)])
pp,rr=s.symbols('p rr',integer=True)
qq,ss=s.symbols('q ss',integer=True,positive=True)
dd=qq*ss;mm=pp*ss;nn=rr*qq
eq(56,'Amplificar α',pp/qq,mm/dd)
eq(56,'Amplificar β',rr/ss,nn/dd)
uu=A**(mm/dd);vv=A**(nn/dd)
eq(57,'Potencia entera del producto positivo',(uu*vv)**dd,uu**dd*vv**dd)
eq(58,'Definición de raíz: u^d',uu**dd,A**mm)
eq(58,'Definición de raíz: v^d',vv**dd,A**nn)
eq(58,'Reunir potencias enteras',A**mm*A**nn,A**(mm+nn))
eq(59,'Identificar raíz del producto',uu*vv,A**((mm+nn)/dd))
eq(59,'Ley de producto racional',A**(pp/qq)*A**(rr/ss),A**(pp/qq+rr/ss))
eq(60,'Potencia entera del cociente positivo',(uu/vv)**dd,uu**dd/vv**dd)
eq(60,'Sustituir potencias de raíces',uu**dd/vv**dd,A**mm/A**nn)
eq(61,'Cociente de potencias enteras',A**mm/A**nn,A**(mm-nn))
eq(61,'Ley de cociente racional',A**(pp/qq)/A**(rr/ss),A**(pp/qq-rr/ss))
ww=(A**(pp/qq))**(rr/ss)
eq(62,'Eliminar denominador exterior',ww**ss,(A**(pp/qq))**rr)
eq(63,'Elevar a q',ww**(ss*qq),((A**(pp/qq))**rr)**qq)
eq(63,'Intercambiar exponentes enteros',((A**(pp/qq))**rr)**qq,((A**(pp/qq))**qq)**rr)
eq(64,'Identificar potencia pr',ww**(ss*qq),A**(pp*rr))
eq(64,'Ley de potencia racional',(A**(pp/qq))**(rr/ss),A**((pp/qq)*(rr/ss)))
check(65,'Cero elevado a exponente positivo',s.Integer(0)**T,0)
chain('67–68','Base negativa, raíz impar real',[s.real_root(-32,5)**3,(-s.Integer(2))**3,-s.Integer(8)])
check(68,'Lado izquierdo contraejemplo',s.sqrt((-s.Integer(1))**2),1)
check(68,'Lado derecho contraejemplo',(-s.Integer(1))**(2*R(1,2)),-1)
check(68,'Los lados no son iguales',s.sqrt((-s.Integer(1))**2)!=(-s.Integer(1))**(2*R(1,2)),True,'contraejemplo')
eq(69,'Cuadrado del producto de raíces',(s.sqrt(P)*s.sqrt(Q))**2,P*Q)
eq(69,'Raíz de producto no negativo',s.sqrt(P)*s.sqrt(Q),s.sqrt(P*Q))
eq(70,'Raíz de cociente, divisor positivo',s.sqrt(P)/s.sqrt(T),s.sqrt(P/T))
chain(71,'Racionalizar1/√3',[1/s.sqrt(3),1/s.sqrt(3)*s.sqrt(3)/s.sqrt(3),s.sqrt(3)/3])
chain(72,'Racionalizar con conjugado',[1/(s.sqrt(5)+2),1/(s.sqrt(5)+2)*(s.sqrt(5)-2)/(s.sqrt(5)-2),s.sqrt(5)-2])
check(72,'Denominador conjugado',(s.sqrt(5)+2)*(s.sqrt(5)-2),1)
check(72,'Conjugado no nulo',s.sqrt(5)-2!=0,True,'dominio')
chain(74,'Radicales semejantes',[s.sqrt(18)+s.sqrt(8),3*s.sqrt(2)+2*s.sqrt(2),5*s.sqrt(2)])
check('76–77','2^4',s.Integer(2)**4,16)
check(77,'Despeje x+1=4',s.Integer(4)-1,3)
check(77,'Sustituir x=3',s.Integer(2)**(3+1),16)
check(77,'Solución exponencial en R',s.solveset(2**(x+1)-16,x,domain=s.S.Reals),s.FiniteSet(3),'conjunto solución')
chain('79–80','Lado exacto baldosa',[s.sqrt(50),s.sqrt(25*2),5*s.sqrt(2)])
check(80,'Cuadrado del lado en cm',(5*s.sqrt(2))**2,50)
check(80,'Lado no negativo',s.ask(s.Q.positive(5*s.sqrt(2))),True,'signo')

bad=[row for row in rows if not row['coincide']]
assert not bad,bad
out=dict(pieza='E-0014-04',laminas_leidas=82,comprobaciones=len(rows),coinciden=len(rows),discrepancias=0,
         nota='Enumeraciones son controles de ejemplos; identidad general combinatoria se revisa por argumento de clases de r! ordenaciones y Pascal. Potencias racionales genéricas verificadas para A>0; real_root para negativos. Unidades de área/longitud cotejadas manualmente. No certifica animación o edición.',detalle=rows)
Path(__file__).with_name('cuentas.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:out[k] for k in ['comprobaciones','coinciden','discrepancias']}))
