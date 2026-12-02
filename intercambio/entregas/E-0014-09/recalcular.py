"""Recálculo independiente de38 JPG. Python3+SymPy; solo escribe cuentas.json.
Identidades universales y conjuntos exactos; ejemplos adicionales rotulados.
"""
from pathlib import Path
from sympy.calculus.util import function_range,continuous_domain
import sympy as s
import json
x,y,u,a,c,b,d=s.symbols('x y u a c b d',real=True)
m=s.Symbol('m',real=True,nonzero=True)
rows=[]
def ck(lam,title,left,right,kind='cuenta'):
 if left==right:ok=True
 elif isinstance(left,s.Set) and isinstance(right,s.Set):ok=s.simplify(s.SymmetricDifference(left,right))==s.S.EmptySet
 else:ok=s.simplify(left-right)==0
 rows.append(dict(lamina=lam,tipo=kind,cuenta=title,obtenido=str(left),esperado=str(right),coincide=bool(ok)))
def chain(lam,title,vs):
 for i in range(len(vs)-1):ck(lam,title+f' paso{i+1}',vs[i],vs[i+1],'identidad')
f=3*x+2;inv=(u-2)/3
chain('4–5','f(2)',[f.subs(x,2),s.Integer(3)*2+2,s.Integer(6)+2,s.Integer(8)])
chain('6–7','Vuelta8→2',[inv.subs(u,8),(s.Integer(8)-2)/3,s.Integer(6)/3,s.Integer(2)])
# Residuos de ecuaciones: sumar/restar o dividir transforma ambos miembros por igual.
chain('9–10','Restar2',[(y-2)-(3*x+2-2),(y-2)-3*x,y-3*x-2])
ck(10,'Dividir ambos miembros por3',((y-2)/3)-(3*x/3),(y-2-3*x)/3,'ecuación equivalente')
ck(11,'Cancelar3',3*x/3,x,'identidad')
ck(11,'Simetría de igualdad',s.solve(s.Eq((y-2)/3,x),x),[(y-2)/3],'solución exacta')
ck(12,'Dominio inversa concreta',continuous_domain(inv,u,s.S.Reals),s.S.Reals,'dominio exacto')
ck(12,'Recorrido inversa concreta',function_range(inv,u,s.S.Reals),s.S.Reals,'recorrido exacto')
ck(12,'Recorrido f',function_range(f,x,s.S.Reals),s.S.Reals,'recorrido exacto')
F=m*x+b;I=(u-b)/m
chain('13–14','Restarb',[(y-b)-(m*x+b-b),(y-b)-m*x,y-m*x-b])
ck(14,'Dividir porm≠0',(y-b)/m-m*x/m,(y-b-m*x)/m,'ecuación equivalente')
ck(15,'Cancelar m',m*x/m,x,'identidad')
ck('15–16','Solución general',s.solve(s.Eq(y,m*x+b),x),[(y-b)/m],'solución exacta')
# Prueba de inyectividad: residuo0 equivale a m(a-c)=0, m≠0.
chain('17–18','Restar término independiente',[(m*a+b)-(m*c+b),(m*a+b-b)-(m*c+b-b),m*a-(m*c+b-b),m*a-m*c,m*(a-c)])
chain('19–20','Dividir porm',[(m*a-m*c)/m,m*a/m-m*c/m,a-m*c/m,a-c])
ck(20,'Única entrada a para salida de c',s.solve(s.Eq(m*a+b,m*c+b),a),[c],'solución exacta')
chain('21–22','Inversa después de original',[I.subs(u,F),((m*x+b)-b)/m,m*x/m,x])
chain('23–24','Original después de inversa',[F.subs(x,I),m*((u-b)/m)+b,(u-b)+b,u])
ck(25,'Punto original',f.subs(x,2),8,'figura')
ck(25,'Punto inverso',inv.subs(u,8),2,'figura')
# Reflexión lineal (x,y)→(y,x) fija y=x y su segunda aplicación es identidad.
ck('25 adicional','Punto fijo en diagonal',s.Matrix([[0,1],[1,0]])*s.Matrix([a,a]),s.Matrix([a,a]),'geometría adicional')
ck('25 adicional','Reflejar dos veces',s.Matrix([[0,1],[1,0]])**2,s.eye(2),'geometría adicional')
for xx in [0,1,2]:ck('25 adicional','f/inv en '+str(xx),inv.subs(u,f.subs(x,xx)),xx,'figura adicional')
ck(26,'Constante en1',s.Integer(5),5)
ck(26,'Constante en2',s.Integer(5),5)
ck(26,'Entradas1 y2 diferentes',s.Ne(1,2),s.S.true,'contraejemplo')
ck(26,'Dos preimágenes del5',len({1,2}),2,'contraejemplo finito; basta para negar unicidad')
D=s.Interval(0,s.oo);R=s.Interval(2,s.oo)
ck('27–28','Recorrido f restringida',function_range(f,x,D),R,'imagen exacta')
ck('27–28','Recorrido inversa restringida',function_range(inv,u,R),D,'imagen exacta')
ck(27,'f(0)',f.subs(x,0),2,'extremo')
ck('27–28','Preimagen de y≥2',s.solve_univariate_inequality(inv>=0,u,relational=False),R,'conjunto exacto')
G=2*x-4;J=(u+4)/2
chain('29–30','Sumar4',[(y+4)-(2*x-4+4),(y+4)-2*x,y-2*x+4])
ck(30,'Dividir ambos miembros por2',(y+4)/2-2*x/2,(y+4-2*x)/2,'ecuación equivalente')
ck(31,'Cancelar2',2*x/2,x,'identidad')
ck(31,'Solución g inversa',s.solve(s.Eq(y,G),x),[(y+4)/2],'solución exacta')
ck('31 adicional','Composición g inversa-g',J.subs(u,G),x,'comprobación adicional')
ck('31 adicional','Composición g-g inversa',G.subs(x,J),u,'comprobación adicional')
for expr,var in [(G,x),(J,u)]:
 ck(31,'Dominio '+str(expr),continuous_domain(expr,var,s.S.Reals),s.S.Reals,'dominio exacto')
 ck(31,'Recorrido '+str(expr),function_range(expr,var,s.S.Reals),s.S.Reals,'recorrido exacto')
pairs=[(1,6),(2,9),(3,12)]
ck(32,'Salidas distintas',len({v for k,v in pairs}),3,'tabla finita completa')
for aa,bb in [(6,9),(9,12),(6,12)]:ck(32,str(aa)+'≠'+str(bb),s.Ne(aa,bb),s.S.true,'comparación')
ck(32,'Tabla inversa',set((v,k) for k,v in pairs),{(6,1),(9,2),(12,3)},'conjunto finito exacto')
for xx,yy in pairs:ck(32,'Recuperar '+str(xx),dict((v,k) for k,v in pairs)[yy],xx,'tabla finita')
C=1200+600*d;CI=(u-1200)/600
chain('33–34','Restar1200',[(4200-1200)-(1200+600*d-1200),(4200-1200)-600*d,3000-600*d])
ck(35,'Dividir por600',s.Integer(3000)/600-600*d/600,(3000-600*d)/600,'ecuación equivalente')
ck(35,'Cancelar600',600*d/600,d,'identidad')
chain('35–36','Cociente',[s.Integer(3000)/600,s.Integer(5)])
ck(36,'Solución distancia',s.solve(s.Eq(C,4200),d),[5],'solución exacta')
ck('36 adicional','Sustitución en modelo',C.subs(d,5),4200,'comprobación adicional; pesos')
ck(36,'Recorrido cobros permitidos',function_range(C,d,s.Interval(0,s.oo)),s.Interval(1200,s.oo),'imagen exacta')
ck('36 adicional','Distancia no negativa',function_range(CI,u,s.Interval(1200,s.oo)),s.Interval(0,s.oo),'recorrido exacto')
ck('36 adicional','Composición cobro inverso',CI.subs(u,C),d,'identidad')
ck('36 adicional','Composición inverso cobro',C.subs(d,CI),u,'identidad')
# Ejemplos generales adicionales, incluidos pendiente negativa y cero.
for mm,bb in [(3,2),(-2,5),(s.Rational(1,2),-1)]:
 FF=F.subs({m:mm,b:bb});II=I.subs({m:mm,b:bb})
 for xx in [-1,0,2]:ck('16 adicional','m='+str(mm)+' b='+str(bb)+' x='+str(xx),II.subs(u,FF.subs(x,xx)),xx,'ejemplo adicional, no prueba universal')
ck('26 adicional','Pendiente0: imagen singleton',function_range(s.Integer(5),x,s.S.Reals),s.FiniteSet(5),'conjunto exacto')
assert all(r['coincide'] for r in rows),[r for r in rows if not r['coincide']]
obj=dict(pieza='E-0014-09',laminas_leidas=38,comprobaciones=len(rows),coinciden=len(rows),discrepancias=0,detalle=rows,nota='Identidades universales bajo m≠0; conjuntos exactos. Ejemplos adicionales rotulados, no prueba por muestreo ni comprobación de cada píxel. No certifica reproducción.')
Path(__file__).with_name('cuentas.json').write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
print(len(rows))
