"""Revisión independiente de 77 JPG: álgebra inicial, igualdad y unidades.
Python3+SymPy. Solo escribe cuentas.json. No modifica originales.
Conjuntos solución, identidades y unidades exactas; adicionales identificados.
"""
from pathlib import Path
import json
import sympy as s
x,a,b,c,l,w,q=s.symbols('x a b c l w q',real=True)
h=s.Symbol('h',real=True,nonzero=True);cn=s.Symbol('c_no_nulo',real=True,nonzero=True)
M,S=s.symbols('metro segundo',positive=True)
KM=1000*M;MIN=60*S;H=3600*S
rows=[]
def ck(lam,title,L,R,kind='cuenta'):
    ok=L==R
    if not ok:
        try:ok=s.simplify(L-R)==0
        except (TypeError,AttributeError):ok=False
    rows.append(dict(lamina=str(lam),tipo=kind,cuenta=title,obtenido=str(L),esperado=str(R),coincide=bool(ok)))
def chain(lam,title,V):
    for i in range(len(V)-1):ck(lam,title+f' paso {i+1}',V[i],V[i+1],'identidad / evaluación')
def sol(lam,title,L,R,expected):
    ck(lam,title,s.solveset(L-R,x,domain=s.S.Reals),expected,'conjunto solución exacto')
chain('5–6','Costo cuadernos',[(3*x).subs(x,2),3*s.Integer(2),s.Integer(6)])
chain('7–9','Fracción y decimal exactos',[s.Rational(1,2),s.Rational('0.50')])
chain('7–9','C=4x en un medio',[(4*x).subs(x,s.Rational(1,2)),4*s.Rational(1,2),s.Rational(4,2),s.Integer(2),4*s.Rational('0.50'),s.Integer(2)])
sol(10,'Expresión que debe valer 19',3*x+4,19,s.FiniteSet(5))
chain('11–13','Perímetro simbólico',[l+w+l+w,2*l+2*w])
chain('11–13','Perímetro en metros',[(2*l+2*w).subs({l:5,w:3}),2*s.Integer(5)+2*s.Integer(3),s.Integer(10)+2*s.Integer(3),s.Integer(10)+6,s.Integer(16)])
ck('11–13 adicional','Cuatro lados, unidad longitud',5*M+3*M+5*M+3*M,16*M,'unidades')
ck(14,'Tres por x',3*x,s.Mul(3,x,evaluate=False),'identidad')
chain('14–15','Combinar semejantes',[3*x+2*x,(3+2)*x,5*x])
chain('16','Distributividad',[2*(x+3),2*x+2*3,2*x+6])
chain('17–19','Comprobar x=2',[2*(s.Integer(2)+3),2*2+6,2*5,10,4+6,10])
chain('20–21','Coeficientes racionales',[s.Rational(1,2)*x+s.Rational(3,4)*x,(s.Rational(1,2)+s.Rational(3,4))*x,(s.Rational(2,4)+s.Rational(3,4))*x,s.Rational(2+3,4)*x,s.Rational(5,4)*x])
chain(22,'Signo del coeficiente',[-2*x+5*x,(-2+5)*x,3*x])
chain('23–24','Distributiva general',[a*(b+c),a*b+a*c])
chain('23–24','Distributiva ejemplo',[3*(x+2),3*x+3*2,3*x+6])
chain('23–24','Áreas, caso x=3',[3*(3+2),3*3+3*2,9+6,15])
ck('23–24 adicional','Área con lados positivos',3*M*(3*M+2*M),9*M**2+6*M**2,'figura / unidad área')
chain(25,'Potencia x³',[x**3,x*x*x])
chain('25–26','Dos al cubo',[s.Integer(2)**3,2*2*2,4*2,8])
chain('27–28','Producto por cero',[a*0,a*(0+0),a*0+a*0,0])
ck(28,'Restar el mismo producto',a*0-a*0,a*0+a*0-a*0,'identidad')
ck(29,'Cociente no nulo inverso del producto',(a/cn)*cn,a,'identidad universal, divisor≠0')
ck(29,'Unicidad del cociente',s.solveset(cn*q-a,q,domain=s.S.Reals),s.FiniteSet(a/cn),'solución exacta con divisor no nulo')
ck('29–30','0·q=5 no tiene solución',s.solveset(s.Integer(0)*q-5,q,domain=s.S.Reals),s.S.EmptySet,'contradicción intencional, no error')
chain(31,'h/h con h≠0',[h/h,s.Integer(1)])
chain(31,'2h/h con h≠0',[2*h/h,s.Integer(2)])
ck('31 adicional','Límite primer cociente',s.limit(h/h,h,0),1,'no evalúa 0/0')
ck('31 adicional','Límite segundo cociente',s.limit(2*h/h,h,0),2,'no evalúa 0/0')
ck('31 adicional','Numerador primero tiende a cero',s.limit(h,h,0),0,'límite')
ck('31 adicional','Numerador segundo tiende a cero',s.limit(2*h,h,0),0,'límite')
for qq in [1,2]:ck(32,'Candidato '+str(qq)+' para 0·q=0',s.Integer(0)*qq,0,'sin unicidad de cociente')
ck('32 adicional','Todos satisfacen 0·q=0',s.solveset(0*q,q,domain=s.S.Reals),s.S.Reals,'no define 0/0')
chain('33–34','Fundamentos A',[(2*x+3).subs(x,4),2*s.Integer(4)+3,8+s.Integer(3),s.Integer(11)])
chain('35–36','Fundamentos B',[-s.Rational(1,2)*x+s.Rational(5,4)*x,(-s.Rational(1,2)+s.Rational(5,4))*x,(-s.Rational(2,4)+s.Rational(5,4))*x,s.Rational(-2+5,4)*x,s.Rational(3,4)*x])
chain('37–38','Fundamentos C costo',[(500+200*x).subs(x,3),500+200*s.Integer(3),s.Integer(500)+600,s.Integer(1100)])
# Propiedades: diferencias conservadas bajo suma/resta; multiplicación no reversible en c=0.
ck(40,'Sumar c conserva diferencia',(a+c)-(b+c),a-b,'identidad universal')
ck(40,'Restar c conserva diferencia',(a-c)-(b-c),a-b,'identidad universal')
ck(41,'Multiplicar igualdad',c*a-c*b,c*(a-b),'identidad universal')
ck(41,'Dividir y recuperar diferencia',(a/cn-b/cn)*cn,a-b,'identidad universal c≠0')
sol('41 adicional','Original x=1',x,1,s.FiniteSet(1))
sol('41 adicional','Multiplicar por cero pierde información',0*x,0*1,s.S.Reals)
chain(42,'Neutros suma/producto/división',[a+0,a,1*a,a/1,a])
for start,title,seq,expected in [
 (43,'Restar siete',[(x+7,12),(x+7-7,12-7),(x,12-7),(x,5)],5),
 (45,'Sumar cuatro',[(x-4,9),(x-4+4,9+4),(x,9+4),(x,13)],13),
 (47,'Dividir por tres',[(3*x,18),(3*x/3,s.Rational(18,3)),(x,s.Rational(18,3)),(x,6)],6),
 (49,'Multiplicar por cinco',[(x/5,4),(5*x/5,5*4),(x,5*4),(x,20)],20),
 (51,'Multiplicar por menos uno',[(-x,8),((-1)*(-x),-1*8),(x,-1*8),(x,-8)],-8)]:
    for j,(L,R) in enumerate(seq):sol(f'{start+j//2}',title+f' paso {j+1}',L,R,s.FiniteSet(expected))
    L,R=seq[0];ck(str(start+1)+' adicional','Comprobar original '+title,L.subs(x,expected),R,'sustitución')
sol(53,'Original del error explicado',x+4,10,s.FiniteSet(6))
sol(53,'Operación distinta produce otra ecuación',x+4-4,10,s.FiniteSet(10))
ck('53 adicional','Conjuntos diferentes',s.FiniteSet(6)==s.FiniteSet(10),False,'error didáctico intencional, no cuenta equivocada del material')
for L,R in [(x+9,16),(x+9-9,16-9),(x,16-9),(x,7)]:sol('54–56','Igualdad A',L,R,s.FiniteSet(7))
chain('55–56','Comprobar A',[s.Integer(7)+9,s.Integer(16)])
for L,R in [(-4*x,28),(-4*x/(-4),s.Rational(28,-4)),(x,s.Rational(28,-4)),(x,-7)]:sol('57–59','Igualdad B',L,R,s.FiniteSet(-7))
chain('58–59','Comprobar B',[-4*(-s.Integer(7)),s.Integer(28)])
for L,R in [(x+3500,9000),(x+3500-3500,9000-3500),(x,9000-3500),(x,5500)]:sol('60–62','Igualdad C ahorro inicial',L,R,s.FiniteSet(5500))
chain(62,'Comprobar ahorro',[s.Integer(5500)+3500,s.Integer(9000)])
# Cada unidad se representa por cantidad exacta en metro / segundo.
ck(64,'Equivalencia km y m',KM,1000*M,'unidades exactas')
ck(64,'Factor conversión igual a uno',1000*M/KM,1,'cantidad adimensional')
chain(65,'2,50 km a m',[s.Rational('2.50')*KM*(1000*M/KM),s.Rational('2.50')*1000*M,2500*M])
chain('66–67','72 km/h a m/s',[72*KM/H*(1000*M/KM)*(H/(3600*S)),s.Rational(72*1000,3600)*M/S,s.Rational(72000,3600)*M/S,20*M/S])
ck('66 adicional','3600 segundos por hora',60*MIN,H,'origen 60×60; falta desarrollo en pieza')
ck('66 adicional','Factor hora a segundo',H/(3600*S),1,'cantidad adimensional')
ck(68,'Dimensión d=vt',(M/S)*S,M,'rapidez constante')
ck('68 adicional','Dimensión longitud no área',(1,0)==(2,0),False,'vectores de exponentes (longitud,tiempo); no comparar valores de símbolos de unidad')
chain(69,'Oferta primera',[s.Rational(3600,3),s.Integer(1200)])
chain(69,'Oferta segunda',[s.Rational(5000,4),s.Integer(1250)])
ck(69,'Menor precio por kilogramo',s.Integer(1200)<1250,s.S.true,'mismas unidades')
chain('70–71','Unidades A',[1800*M*(KM/(1000*M)),s.Rational(1800,1000)*KM,s.Rational('1.80')*KM])
ck('70–71 adicional','Comprobar retorno metros',s.Rational('1.80')*1000,1800,'conversión inversa')
chain('72–73','Unidades B',[s.Rational('1.50')*H*(60*MIN/H),90*MIN,90*MIN*(60*S/MIN),5400*S])
ck('72–73 adicional','Hora y media',s.Rational(3,2)*3600,5400,'segundos')
chain('74','Tiempo caminata',[s.Integer(5)*MIN*(60*S/MIN),s.Integer(5)*60*S,300*S])
chain(75,'Distancia caminata',[s.Rational('1.20')*M/S*(300*S),s.Rational('1.20')*300*M,360*M])
ck('75 adicional','Comprobar razón distancia/tiempo',360*M/(300*S),s.Rational('1.20')*M/S,'rapidez constante, no velocidad vectorial')
assert all(vv['coincide'] for vv in rows),[vv for vv in rows if not vv['coincide']]
obj=dict(pieza='E-0014-14',laminas_leidas=77,comprobaciones=len(rows),coinciden=len(rows),discrepancias=0,detalle=rows,nota='Identidades, conjuntos exactos y unidades. Los errores didácticos intencionales L29–32/53 se verifican como contradicción/no unicidad/no equivalencia, no como cuentas equivocadas del autor. No certifica edición ni reproducción.')
Path(__file__).with_name('cuentas.json').write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
print(len(rows))
