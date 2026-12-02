"""Recálculo independiente de los58 JPG de Álgebra I2ª parte Tomo1.
Python3+SymPy. Transcripción manual; solo escribe cuentas.json junto al script.
Las comparaciones de conjuntos son exactas; muestras de curvas son controles adicionales.
"""
from pathlib import Path
import sympy as s
import json
from sympy.calculus.util import continuous_domain, function_range
x,n,c=s.symbols('x n c',real=True)
rows=[]
def ck(lam,title,left,right,kind='cuenta'):
 if left==right: ok=True
 elif isinstance(left,s.Set) and isinstance(right,s.Set): ok=s.simplify(s.SymmetricDifference(left,right))==s.S.EmptySet
 elif isinstance(left,(set,dict,list,tuple)) or isinstance(right,(set,dict,list,tuple)): ok=left==right
 else: ok=s.simplify(left-right)==0
 rows.append(dict(lamina=lam,tipo=kind,cuenta=title,obtenido=str(left),esperado=str(right),coincide=bool(ok)))
def chain(lam,title,vals):
 for i in range(len(vals)-1):ck(lam,title+f' · transición{i+1}',vals[i],vals[i+1],'identidad')
f=2*x+1
for xx,prod,res in [(0,0,1),(1,2,3),(2,4,5)]:
 chain('7–11','Evaluación f('+str(xx)+')',[f.subs(x,xx),s.Integer(2)*xx+1,s.Integer(prod)+1,s.Integer(res)])
ck(12,'Dominio explícito',s.FiniteSet(*[a for a,b in [(0,1),(1,3),(2,5)]]),s.FiniteSet(0,1,2),'proyección exacta')
ck(12,'Recorrido finito',s.FiniteSet(*[f.subs(x,i) for i in [0,1,2]]),s.FiniteSet(1,3,5),'imagen exacta')
ck(13,'Recorrido contenido en C=R',s.FiniteSet(1,3,5).is_subset(s.S.Reals),True,'inclusión')
# Intervalos: condiciones exactas y controles de los dos extremos.
I=s.Interval.Ropen(-2,3)
ck(14,'Doble desigualdad -2≤x<3',s.reduce_inequalities([x>=-2,x<3],x).as_set(),I,'conjunto solución')
intervals=[(15,s.Interval(1,4),True,True),(16,s.Interval.open(1,4),False,False),(17,s.Interval.Ropen(1,4),True,False),(18,s.Interval.Lopen(1,4),False,True)]
for lam,J,left,right in intervals:
 ck(lam,'Pertenencia extremo1',J.contains(1),s.S.true if left else s.S.false,'extremo')
 ck(lam,'Pertenencia extremo4',J.contains(4),s.S.true if right else s.S.false,'extremo')
 ck(lam,'Punto interior5/2',J.contains(s.Rational(5,2)),s.S.true,'adicional')
 ck(lam,'Punto exterior0',J.contains(0),s.S.false,'adicional')
ck(19,'x≥2',s.solve_univariate_inequality(x>=2,x,relational=False),s.Interval(2,s.oo),'conjunto solución')
ck(19,'x<2',s.solve_univariate_inequality(x<2,x,relational=False),s.Interval.open(-s.oo,2),'conjunto solución')
ck(19,'2 incluido en semirrecta superior',s.Interval(2,s.oo).contains(2),s.S.true,'extremo')
ck(19,'2 excluido de semirrecta inferior',s.Interval.open(-s.oo,2).contains(2),s.S.false,'extremo')
ck(20,'Reales salvo1',s.Union(s.Interval.open(-s.oo,1),s.Interval.open(1,s.oo)),s.Complement(s.S.Reals,s.FiniteSet(1)),'conjunto exacto')
ck(20,'1 excluido',s.Complement(s.S.Reals,s.FiniteSet(1)).contains(1),s.S.false,'extremo')
ck(21,'Dominio segmento',s.reduce_inequalities([x>=-1,x<2],x).as_set(),s.Interval.Ropen(-1,2),'conjunto solución')
ck(21,'Imagen exacta de x+1',function_range(x+1,x,s.Interval.Ropen(-1,2)),s.Interval.Ropen(0,3),'imagen exacta')
for xx,yy in [(-1,0),(0,1),(1,2),(2,3)]:ck('21 figura','Coordenada '+str(xx),(x+1).subs(x,xx),yy,'punto; x=2 es extremo excluido')
ck(21,'Extremo x=2 fuera del dominio',s.Interval.Ropen(-1,2).contains(2),s.S.false,'extremo')
ck(21,'Salida3 fuera del recorrido',s.Interval.Ropen(0,3).contains(3),s.S.false,'extremo')
g=1/(x-2)
ck('22–24','Dominio racional',continuous_domain(g,x,s.S.Reals),s.Complement(s.S.Reals,s.FiniteSet(2)),'dominio exacto')
ck(23,'Sumar2: diferencia se conserva',(x-2+2)-(0+2),(x-2)-0,'identidad')
ck(23,'Cancelar opuestos',x-2+2,x,'identidad')
ck(24,'0+2',s.Integer(0)+2,2)
ck(24,'Cero denominador',s.solveset(x-2,x,domain=s.S.Reals),s.FiniteSet(2),'conjunto exacto')
h=s.sqrt(x+1)
ck('25–27','Dominio raíz',continuous_domain(h,x,s.S.Reals),s.Interval(-1,s.oo),'dominio exacto')
ck(26,'Restar1: diferencia se conserva',(x+1-1)-(0-1),(x+1)-0,'identidad')
ck(26,'Cancelar opuestos',x+1-1,x,'identidad')
ck(27,'0−1',s.Integer(0)-1,-1)
ck(27,'Raíz de cero en extremo',h.subs(x,-1),0,'extremo')
F=s.sqrt(x+1)/(x-2)
DF=s.Union(s.Interval.Ropen(-1,2),s.Interval.open(2,s.oo))
ck('28–29','Dominio simultáneo exacto',continuous_domain(F,x,s.S.Reals),DF,'dominio exacto')
ck('28–29','Intersección de restricciones',s.Interval(-1,s.oo).intersect(s.Complement(s.S.Reals,s.FiniteSet(2))),DF,'conjunto exacto')
for xx,b in [(-2,False),(-1,True),(0,True),(2,False),(3,True)]:ck('28–29 adicional','Dominio en '+str(xx),DF.contains(xx),s.S.true if b else s.S.false,'pertenencia')
A=s.sqrt(7-n)
DA=s.Range(1,8)
ck('30–32','Dominio real previo',continuous_domain(A,n,s.S.Reals),s.Interval(-s.oo,7),'dominio exacto')
ck('30–32','Dominio natural, N comienza1',s.Interval(-s.oo,7).intersect(s.S.Naturals),DA,'dominio exacto')
ck(31,'Sumar n conserva diferencia',(7-n+n)-(0+n),(7-n)-0,'identidad')
ck(31,'Cancelar opuestos',7-n+n,s.Integer(7),'identidad')
ck(32,'0+n',0+n,n,'identidad')
ck(32,'Enumeración natural',s.FiniteSet(*list(DA)),s.FiniteSet(1,2,3,4,5,6,7),'conjunto exacto')
chain('33–34','A(3)',[A.subs(n,3),s.sqrt(s.Integer(7)-3),s.sqrt(4),s.Integer(2)])
ck(34,'Cuadrado de2',s.Integer(2)**2,4)
ck(34,'Radicando para8',s.Integer(7)-8,-1)
ck(34,'8 excluido del dominio',DA.contains(8),s.S.false,'dominio')
ck('32 adicional','A(7) extremo',A.subs(n,7),0,'adicional')
B=2/(n-3)
ck(35,'Cero denominador',s.solveset(n-3,n,domain=s.S.Reals),s.FiniteSet(3),'dominio')
DB=s.Union(s.Range(1,3),s.Range(4,s.oo)) # N\{3}, forma canónica comparable por SymPy
ck(35,'Dominio natural de B',continuous_domain(B,n,s.S.Reals).intersect(s.S.Naturals),DB,'dominio exacto')
for nn,vv in [(1,-1),(2,-2),(4,2),(5,1),(6,s.Rational(2,3))]:ck('35 adicional','B('+str(nn)+')',B.subs(n,nn),vv,'adicional; prueba denominador negativo permitido')
ck(36,'−2 pertenece',I.contains(-2),s.S.true,'pertenencia')
ck(36,'−2≤−2',s.Le(-2,-2),s.S.true,'comparación')
ck(36,'−2<3',s.Lt(-2,3),s.S.true,'comparación')
ck(36,'3<3 falso',s.Lt(3,3),s.S.false,'comparación')
ck(36,'3 no pertenece',I.contains(3),s.S.false,'pertenencia')
ck('37–38','Dominio raíz x−4',continuous_domain(s.sqrt(x-4),x,s.S.Reals),s.Interval(4,s.oo),'dominio exacto')
ck(37,'Sumar4 conserva diferencia',(x-4+4)-(0+4),(x-4)-0,'identidad')
ck(38,'Cancelar opuestos',x-4+4,x,'identidad')
ck(38,'0+4',s.Integer(0)+4,4)
ck(38,'Extremo permitido',s.sqrt(x-4).subs(x,4),0,'extremo')
C=500*x
ck(39,'Dominio masas',s.reduce_inequalities([x>=0,x<=8],x).as_set(),s.Interval(0,8),'conjunto exacto')
chain(40,'C(0)',[C.subs(x,0),s.Integer(500)*0,s.Integer(0)])
chain(41,'C(8)',[C.subs(x,8),s.Integer(500)*8,s.Integer(4000)])
ck(42,'Recorrido exacto del cobro',function_range(C,x,s.Interval(0,8)),s.Interval(0,4000),'imagen exacta')
ck('42 adicional','Inversa para justificar todo el intervalo',C.subs(x,c/500),c,'identidad adicional')
for cc,mm in [(0,0),(4000,8),(250,s.Rational(1,2))]:ck('42 adicional','Masa por cobro '+str(cc),s.Rational(cc,500),mm,'unidades pesos/(pesos/kg)=kg')
for xx,yy in [(1,4),(2,7),(3,10)]:ck(44,'3x+1 en '+str(xx),(3*x+1).subs(x,xx),yy)
for xx in [-2,2]:ck(45,'x² en '+str(xx),(x*x).subs(x,xx),4)
def isfun(pairs):
 d={}
 for a,b in pairs:d.setdefault(a,set()).add(b)
 return all(len(out)==1 for out in d.values())
for lam,pairs,expected in [(44,[(1,4),(2,7),(3,10)],True),(45,[(-2,4),(2,4)],True),(46,[(1,2),(1,5),(3,4)],False),(54,[(1,5),(2,5),(3,8)],True),(55,[(0,1),(0,-1),(2,3)],False),(56,[('cliente','telefono1'),('cliente','telefono2')],False)]:
 ck(lam,'Unicidad salida',isfun(pairs),expected,'relación finita exacta')
ck(47,'Dos puntos en la vertical x=1',len({b for a,b in [(1,2),(1,5),(3,4)] if a==1}),2,'gráfica')
ck(49,'Dos puntos en vertical x=2',len({b for a,b in [(0,2),(2,0),(2,3)] if a==2}),2,'gráfica')
for xx in [-2,0,2]:ck('49–50 adicional','Horizontales, x='+str(xx),s.Integer(2),2,'ejemplo; unicidad general por constante')
for xx,yy in [(-2,-5),(-1,-3),(0,-1),(1,1),(2,3),(3,5)]:ck('51 figura','Recta x='+str(xx),(2*x-1).subs(x,xx),yy,'control adicional de figura')
for xx,yy in [(-3,9),(-2,4),(-1,1),(0,0),(1,1),(2,4),(3,9)]:ck('52 figura','Parábola x='+str(xx),(x*x).subs(x,xx),yy,'control adicional de figura')
# Contraejemplos para la no determinación L53: no se atribuyen estas reglas a la lámina.
f1=2*x; f2=2*x+(x-1)*(x-2)
for xx in [1,2]:ck('53 adicional','Reglas coinciden en '+str(xx),f1.subs(x,xx),f2.subs(x,xx),'contraejemplo adicional')
ck('53 adicional','Primera regla en3',f1.subs(x,3),6,'contraejemplo adicional')
ck('53 adicional','Segunda regla en3',f2.subs(x,3),8,'contraejemplo adicional')
assert all(r['coincide'] for r in rows),[r for r in rows if not r['coincide']]
obj=dict(pieza='E-0014-07',laminas_leidas=58,comprobaciones=len(rows),coinciden=len(rows),discrepancias=0,detalle=rows,nota='Conjuntos finitos y dominios exactos. Muestreos de figura rotulados adicionales, no demostración universal ni control de cada píxel. Lógica de prueba vertical leída manualmente. No certifica animaciones.')
Path(__file__).with_name('cuentas.json').write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
print(len(rows))
