"""Recálculo independiente de37 JPG. Python3+SymPy;solo escribe cuentas.json.
Puntos,identidades y unidades;controles adicionales rotulados. No certifica reproducción.
"""
from pathlib import Path
import sympy as s
import json
x,t,a,b=s.symbols('x t a b',real=True)
dx=s.Symbol('dx',real=True,nonzero=True);dy,v=s.symbols('dy v',real=True)
rows=[]
def ck(lam,title,L,R,kind='cuenta'):
 ok=L==R or s.simplify(L-R)==0
 rows.append(dict(lamina=lam,tipo=kind,cuenta=title,obtenido=str(L),esperado=str(R),coincide=bool(ok)))
def chain(lam,title,V):
 for j in range(len(V)-1):ck(lam,title+f' paso{j+1}',V[j],V[j+1],'identidad')
spos=t*t-t+2
for tt,val in [(1,2),(4,14)]:ck('4–13','s('+str(tt)+')',spos.subs(t,tt),val,'dato/figura')
chain('5–6','Cambio posición',[spos.subs(t,4)-spos.subs(t,1),s.Integer(14)-2,s.Integer(12)])
chain('6–7','Tiempo transcurrido',[s.Integer(4)-1,s.Integer(3)])
chain('8–9','Tasa posición',[s.Rational(14-2,4-1),s.Rational(12,3),s.Integer(4)])
ck('10–11','Dividir ecuación porΔx≠0',(dy-v*dx)/dx,dy/dx-v,'ecuación equivalente')
ck(11,'Cancelar Δx',v*dx/dx,v,'identidad')
ck('11 adicional','Solución tasa',s.solve(s.Eq(dy,v*dx),v),[dy/dx],'solución exacta')
# Invertir ambos órdenes,pues a≠b; a<b en presentación.
y1,y2=s.symbols('y1 y2',real=True)
ck('12–15','Invertir ambos órdenes',(y2-y1)/(b-a),(y1-y2)/(a-b),'identidad universal a≠b')
ck('15 adicional','Invertir solo numerador cambia signo',(y1-y2)/(b-a),-(y2-y1)/(b-a),'identidad universal a≠b')
chain('14–15','Orden invertido',[s.Rational(2-14,1-4),-s.Integer(12)/(1-4),s.Rational(-12,-3),s.Integer(4)])
# Secante L13:y=4t−2, pasa por ambos extremos de la parábola.
for tt,val in [(1,2),(4,14)]:ck(13,'Secante en '+str(tt),(4*t-2).subs(t,tt),val,'figura')
ck(13,'Δx',s.Integer(4)-1,3,'figura')
ck(13,'Δy',s.Integer(14)-2,12,'figura')
ck('13 adicional','Pendiente secante',s.diff(4*t-2,t),4,'control adicional')
F=4-(t-2)**2
for tt,val in [(0,0),(2,4),(3,3)]:ck('16–18','F('+str(tt)+')',F.subs(t,tt),val,'dato/figura')
chain('16–18','Promedio positivo',[s.Rational(3-0,3-0),s.Integer(3)/(3-0),s.Rational(3,3),s.Integer(1)])
ck(18,'F3<F2',F.subs(t,3)<F.subs(t,2),s.S.true,'comparación')
# Verifica disminución en todo[2,3] por diferencia para a<b.
u=s.Symbol('u',positive=True);w=s.Symbol('w',nonnegative=True)
ck('18 adicional','Diferencia F(b)−F(a)',F.subs(t,b)-F.subs(t,a),(a-b)*(a+b-4),'identidad')
ck('18 adicional','Signo al tomar a=2+w,b=a+u',s.simplify(((a-b)*(a+b-4)).subs({a:2+w,b:2+w+u}))<0,s.S.true,'signo universal para cualquier par admisible en[2,3]')
for xx,val in [(-1,1),(0,0),(1,1)]:ck('19–21','Parábola x² en'+str(xx),(x*x).subs(x,xx),val,'dato/figura')
chain('19–21','Promedio nulo',[s.Rational(1-1,1-(-1)),s.Integer(0)/(1-(-1)),s.Rational(0,2),s.Integer(0)])
ck(21,'Interior diferente de extremos',s.Ne(0,1),s.S.true,'contraejemplo no constante')
# Datos de temperatura;segmentos de la imagen no se infieren como medición continua.
T={0:8,2:12,4:12,6:6}
chain('22–24','Primera tasa',[s.Rational(T[2]-T[0],2-0),s.Integer(4)/(2-0),s.Rational(4,2),s.Integer(2)])
chain('24–26','Segunda tasa',[s.Rational(T[6]-T[4],6-4),-s.Integer(6)/(6-4),s.Rational(-6,2),-s.Integer(3)])
ck(26,'2>−3',s.Gt(2,-3),s.S.true,'comparación de tasas con signo')
ck(26,'Magnitud descenso3>subida2',s.Gt(s.Abs(-3),s.Abs(2)),s.S.true,'comparación de tamaños')
ck('26 adicional','Tramo constante[2,4]',s.Rational(T[4]-T[2],4-2),0,'adicional')
chain('27–29','EjercicioA',[s.Rational(17-5,6-2),s.Integer(12)/(6-2),s.Rational(12,4),s.Integer(3)])
for tt,val in [(2,5),(6,17)]:ck('27–29 figura','Recta por punto'+str(tt),(3*t-1).subs(t,tt),val,'figura;interpolante no único')
chain('30–32','EjercicioB',[s.Rational(12-18,2-0),-s.Integer(6)/(2-0),s.Rational(-6,2),-s.Integer(3)])
chain('33–35','Contador descarga',[s.Rational(450-150,8-2),s.Integer(300)/(8-2),s.Rational(300,6),s.Integer(50)])
ck('35 adicional','Cambio neto no es total final',s.Integer(450)-150,300,'MB')
ck('35 adicional','Comprobación tasa×tiempo',s.Integer(50)*6,300,'MB/min × min = MB')
ck('35 adicional','Conversión50MB/min aMB/s',s.Rational(50,60),s.Rational(5,6),'unidades adicionales, no confundir conMb/s')
ck('9 adicional','Comprobación4m/s×3s',s.Integer(4)*3,12,'m/s × s = m')
ck('32 adicional','Comprobación−3°C/h×2h',-s.Integer(3)*2,-6,'°C')
# Las dos lecturas no determinan trayectoria:otra función con mismos extremos.
alt=spos+(t-1)*(t-4)
for tt in [1,4]:ck('5 adicional','Curvas con mismos extremos'+str(tt),alt.subs(t,tt),spos.subs(t,tt),'contraejemplo de unicidad adicional')
ck('5 adicional','Distinto valor interior',s.Ne(alt.subs(t,2),spos.subs(t,2)),s.S.true,'contraejemplo adicional')
assert all(z['coincide'] for z in rows),[z for z in rows if not z['coincide']]
obj=dict(pieza='E-0014-12',laminas_leidas=37,comprobaciones=len(rows),coinciden=len(rows),discrepancias=0,detalle=rows,nota='Tasas promedio y unidades comprobadas. Curva elegida no inferida de dos mediciones. Identidades bajo entradas distintas. No certifica cada píxel ni reproducción.')
Path(__file__).with_name('cuentas.json').write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
print(len(rows))
