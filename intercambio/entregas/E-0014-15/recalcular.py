"""Revisión independiente de59 JPG. Python3+SymPy, solo escribe cuentas.json.
Puntos, intersecciones, pendiente y unidades. No certifica reproducción.
"""
from pathlib import Path
import json
import sympy as s
x,y,t,m,b,x1,x2,y1,y2=s.symbols('x y t m b x1 x2 y1 y2',real=True)
dx=s.Symbol('dx',real=True,nonzero=True)
rows=[]
def ck(lam,title,L,R,kind='cuenta'):
    ok=L==R
    if not ok:
        try:ok=s.simplify(L-R)==0
        except (TypeError,AttributeError):ok=False
    rows.append(dict(lamina=str(lam),tipo=kind,cuenta=title,obtenido=str(L),esperado=str(R),coincide=bool(ok)))
def chain(lam,title,V):
    for j in range(len(V)-1):ck(lam,title+f' paso{j+1}',V[j],V[j+1],'identidad / evaluación')
def sol(lam,title,L,R,target):
    ck(lam,title,s.solveset(L-R,x,domain=s.S.Reals),s.FiniteSet(target),'conjunto solución exacto')
ck(4,'Par ordenado P',s.Tuple(2,3),s.Tuple(2,3),'abscisa2/ordenada3, figura')
ck(5,'Orden importa',s.Tuple(2,3)==s.Tuple(3,2),False,'pares distintos')
for quad,(xx,yy),signs in [('I',(2,3),(1,1)),('II',(-2,3),(-1,1)),('III',(-2,-3),(-1,-1)),('IV',(2,-3),(1,-1))]:
    ck('5 adicional','Signos cuadrante'+quad,s.Tuple(s.sign(xx),s.sign(yy)),s.Tuple(*signs),'contraejemplo/testigo de lectura, ejes excluidos')
f=2*x+1
for xx,yy in [(0,1),(1,3),(2,5)]:ck('6–12/36–39','Fila y punto '+str(xx),f.subs(x,xx),yy,'tabla / figura')
chain('7–9','Evaluar abscisa0',[f.subs(x,0),2*s.Integer(0)+1,s.Integer(0)+1,s.Integer(1)])
chain('10–11','Evaluar abscisa1',[f.subs(x,1),2*s.Integer(1)+1,s.Integer(2)+1,s.Integer(3)])
chain('11–12','Evaluar abscisa2',[f.subs(x,2),2*s.Integer(2)+1,s.Integer(4)+1,s.Integer(5)])
g=-x+4
for xx,yy in [(0,4),(2,2),(4,0)]:ck('13–14','Fila y punto '+str(xx),g.subs(x,xx),yy,'tabla / figura')
chain('15–16','Corte vertical recta2x+1',[f.subs(x,0),2*s.Integer(0)+1,s.Integer(0)+1,s.Integer(1)])
for lam,L,R in [(17,0,2*x+1),(17,-1,2*x+1-1),(18,-1,2*x),(19,-s.Rational(1,2),2*x/2),(19,-s.Rational(1,2),x),(20,x,-s.Rational(1,2))]:
    sol(lam,'Corte horizontal',s.sympify(L),s.sympify(R),-s.Rational(1,2))
ck('20 adicional','Sustituir corte horizontal',f.subs(x,-s.Rational(1,2)),0,'comprobación en original')
ck(21,'Recta horizontal, cualquier x',s.Integer(3),3,'ordenada constante')
for xx in [-2,0,2]:ck('21 adicional','Horizontal ordenada en'+str(xx),s.Integer(3),3,'testigo de figura, no prueba universal')
ck('21/43–45','Vertical dos puntos mismo x',s.Integer(2),2,'P1/P2 abscisa')
ck('21/43–45','Vertical distintas salidas',s.Ne(1,4),s.S.true,'no es función de esa abscisa')
chain('22–23','Ejercicio A pertenencia',[2*s.Integer(2)+1,s.Integer(4)+1,s.Integer(5)])
chain('24–25','Ejercicio B vertical',[g.subs(x,0),-s.Integer(0)+4,s.Integer(0)+4,s.Integer(4)])
for lam,L,R in [(26,0,-x+4),(26,x,-x+4+x),(27,x,-x+4+x),(27,x,4)]:sol(lam,'B corte horizontal',s.sympify(L),s.sympify(R),4)
for xx,yy in [(0,4),(4,0)]:ck('27 adicional','B comprobar corte '+str(xx),g.subs(x,xx),yy,'comprobación')
V=10+2*t
chain('28–29','Agua tras3min',[V.subs(t,3),10+2*s.Integer(3),s.Integer(10)+6,s.Integer(16)])
ck('29 adicional','Agua inicial',V.subs(t,0),10,'litros')
ck('29 adicional','Cambio agua',V.subs(t,3)-V.subs(t,0),6,'litros, sin pérdidas ni rebalse')
chain('31–32','Cambio horizontal',[s.Integer(4)-1,s.Integer(3)])
chain(33,'Cambio vertical',[s.Integer(8)-2,s.Integer(6)])
chain('34–35','Pendiente primer par',[s.Rational(8-2,4-1),s.Rational(6,3),s.Integer(2)])
for xx,yy in [(1,2),(4,8)]:ck('31–35','Recta de figura en'+str(xx),(2*x).subs(x,xx),yy,'figura')
chain(37,'Tabla cambio vertical',[s.Integer(5)-1,s.Integer(4)])
chain(38,'Tabla cambio horizontal',[s.Integer(2)-0,s.Integer(2)])
chain(39,'Tabla pendiente',[s.Rational(5-1,2-0),s.Rational(4,2),s.Integer(2)])
# Constancia sobre cualquier recta y=mx+b, x2=x1+dx, dx≠0.
chain('30/40 adicional','Pendiente independiente del par',[(m*(x1+dx)+b-(m*x1+b))/dx,m*dx/dx,m])
ck('40 adicional','Diferencia ordenadas',m*x2+b-(m*x1+b),m*(x2-x1),'identidad universal, desarrollo falta en pieza')
ck(41,'Cambiar ambos órdenes',(y1-y2)/(x1-x2),-(y2-y1)/(-(x2-x1)),'identidad universal x2≠x1')
ck(41,'Cancelar ambos signos',-(y2-y1)/(-(x2-x1)),(y2-y1)/(x2-x1),'identidad universal x2≠x1')
ck('41 adicional','Cambiar solo numerador cambia signo',(y1-y2)/(x2-x1),-(y2-y1)/(x2-x1),'identidad universal x2≠x1')
for slope,label in [(1,'creciente'),(-1,'decreciente'),(0,'horizontal')]:
    ck('42 adicional','Diferencia para '+label,slope*(x1+dx)-slope*x1,slope*dx,'identidad, dx>0 para lectura izquierda/derecha')
    avance=s.Symbol('avance',positive=True)
    ck('42 adicional','Signo con avance positivo '+label,s.sign(slope*avance),s.Integer(slope),'universal para avance>0; horizontal no figura rotulada en L42')
for xx,yy,expr in [(2,2,x),(-2,-2,x),(2,-2,-x),(-2,2,-x)]:ck(42,'Recta de signo, punto '+str((xx,yy)),expr.subs(x,xx),yy,'figura')
chain('43–44','Vertical Δy',[s.Integer(4)-1,s.Integer(3)])
chain('44–45','Vertical Δx',[s.Integer(2)-2,s.Integer(0)])
ck('45 adicional','No existe cociente3/0',s.solveset(0*x-3,x,domain=s.S.Reals),s.S.EmptySet,'sin evaluar 3/0 como número')
ck('46–48','Pendiente fraccionaria',s.Rational(2,3),s.Rational(2,3),'dato')
chain('47–48','Construir Q',[s.Tuple(0+3,1+2),s.Tuple(3,1+2),s.Tuple(3,3)])
ck('48 adicional','Comprobar pendiente entre P/Q',s.Rational(3-1,3-0),s.Rational(2,3),'comprobación')
for xx,yy in [(0,1),(3,3)]:ck('46–48','Recta fraccionaria en'+str(xx),(s.Rational(2,3)*x+1).subs(x,xx),yy,'figura')
chain('49','Pendiente A Δy',[s.Integer(7)-3,s.Integer(4)])
chain(50,'Pendiente A Δx',[s.Integer(3)-1,s.Integer(2)])
chain(51,'Pendiente A',[s.Rational(7-3,3-1),s.Rational(4,2),s.Integer(2)])
for xx,yy in [(1,3),(3,7)]:ck('49–51','A recta en'+str(xx),(2*x+1).subs(x,xx),yy,'figura')
chain(52,'Pendiente B Δy',[s.Integer(1)-5,-s.Integer(4)])
chain(53,'Pendiente B Δx',[s.Integer(4)-0,s.Integer(4)])
chain(54,'Pendiente B',[s.Rational(1-5,4-0),s.Rational(-4,4),-s.Integer(1)])
for xx,yy in [(0,5),(4,1)]:ck('52–54','B recta en'+str(xx),(-x+5).subs(x,xx),yy,'figura')
chain('55–57','Rampa',[s.Rational('0.60')/s.Rational('3.00'),s.Rational('0.20'),s.Rational(20,100),20*s.Rational(1,100)])
ck(56,'Un porciento',s.Rational(1,100),s.Rational('0.01'),'definición')
ck('57 adicional','Veinte cm por metro',s.Rational(20,100)/1,s.Rational('0.20'),'misma unidad de longitud')
U=s.Symbol('metro',positive=True)
ck('57 adicional','Rampa razón sin unidad',s.Rational('0.60')*U/(s.Rational('3.00')*U),s.Rational(1,5),'unidades')
ck('57 adicional','Longitud inclinada distinta',s.Rational('3.00')**2+s.Rational('0.60')**2,s.Rational(234,25),'cuadrado de hipotenusa, no denominador de pendiente')
assert all(vv['coincide'] for vv in rows),[vv for vv in rows if not vv['coincide']]
obj=dict(pieza='E-0014-15',laminas_leidas=59,comprobaciones=len(rows),coinciden=len(rows),discrepancias=0,detalle=rows,nota='Incluye puntos, identidades, conjuntos exactos y controles adicionales identificados. Pendiente vertical no se evalúa como número. No certifica cada píxel ni reproducción.')
Path(__file__).with_name('cuentas.json').write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
print(len(rows))
