"""Recálculo independiente de70 JPG. Python3+SymPy; transcripción manual.
Identidades polinomiales sobre R; cocientes de funciones solo en su dominio.
Genera cuentas.json únicamente en esta carpeta.
"""
from pathlib import Path
import json
import sympy as s
x,y,t=s.symbols('x y t',real=True)
a,r=s.symbols('a r',real=True)
rows=[]
def ck(lam,title,left,right,kind='cuenta'):
 ok=left==right
 if not ok:ok=s.simplify(left-right)==0
 rows.append(dict(lamina=lam,tipo=kind,cuenta=title,obtenido=str(left),esperado=str(right),coincide=bool(ok)))
def chain(lam,title,vals):
 for j in range(len(vals)-1):ck(lam,title+f' · transición{j+1}',vals[j],vals[j+1],'identidad')
L=2+2*t;G=2*2**t
for z,expected in [(0,2),(1,4),(3,8)]:ck(4,'L('+str(z)+')',L.subs(t,z),expected)
for z,expected in [(0,2),(1,4),(2,8),(3,16),(6,128)]:ck(4,'G('+str(z)+')',G.subs(t,z),expected)
for j,v in enumerate([3,6,12,24]):ck(5,'Tabla índice'+str(j),3*s.Integer(2)**j,v)
for j,v in enumerate([3,6,12]):ck(5,'Diferencia consecutiva',s.Integer([3,6,12,24][j+1])-[3,6,12,24][j],v)
for j in range(3):ck(5,'Razón consecutiva',s.Rational([3,6,12,24][j+1],[3,6,12,24][j]),2)
V0,b=s.symbols('V0 b',positive=True)
ck(6,'Valor inicial de V0*b^t',(V0*b**t).subs(t,0),V0)
p=s.Symbol('p',real=True)
ck(6,'Incremento proporcional',V0+p*V0,V0*(1+p),'identidad')
ck(6,'Disminución proporcional',V0-p*V0,V0*(1-p),'identidad')
ck(8,'Semivida:recíproco',80*s.Rational(1,2)**t,80*2**(-t),'identidad')
ck(8,'Semivida:período adicional',80*s.Rational(1,2)**(t+1),s.Rational(1,2)*80*s.Rational(1,2)**t,'identidad')
chain('10–11','Crecimiento',[5*s.Integer(3)**2,s.Integer(5)*9,s.Integer(45)])
ck(13,'12/4',s.Rational(12,4),3);ck(13,'36/12',s.Rational(36,12),3)
for j,v in enumerate([4,12,36]):ck(14,'Modelo de tabla',4*s.Integer(3)**j,v)
chain('16–17','Depósito',[80*s.Rational(1,2)**3,s.Integer(80)/8,s.Integer(10)])
# Tabla de primeros términos del modelo de semivida:control adicional.
for j,v in enumerate([80,40,20,10]):ck('8/16 adicional','V'+str(j),80*s.Rational(1,2)**j,v)
ck(19,'Grado de3x²−2x+5',s.degree(3*x*x-2*x+5,x),2)
ck(19,'Grado constante no nula',s.degree(s.Integer(5),x),0)
ck(20,'Grado total2x²y',s.Poly(2*x*x*y,x,y).total_degree(),3)
ck(20,'Términos semejantes',2*x*x*y+5*x*x*y,7*x*x*y,'identidad')
P=2*x*x*y+3*x*y*y-y;Q=x*x*y-x*y*y+2*y
chain('21–23','Resta multivariable',[P-Q,2*x*x*y+3*x*y*y-y-(x*x*y-x*y*y+2*y),2*x*x*y+3*x*y*y-y-x*x*y+x*y*y-2*y,(2-1)*x*x*y+(3+1)*x*y*y+(-1-2)*y,x*x*y+4*x*y*y-3*y])
chain('24–25','Producto monomios',[(-2*x*x*y)*(3*x*y**3),(-s.Integer(2)*3)*(x*x*x)*(y*y**3),-6*(x*x*x)*(y*y**3),-6*x**3*(y*y**3),-6*x**3*y**4])
P=2*x*x+3*x-1;Q=x*x-x+4
chain('26–27','Suma',[P+Q,(2+1)*x*x+(3-1)*x+(-1+4),3*x*x+2*x+3])
chain('27–28','Resta',[P-Q,2*x*x+3*x-1-(x*x-x+4),2*x*x+3*x-1-x*x+x-4,x*x+4*x-5])
chain('29–30','Área monomio',[3*x*(x+2),3*x*x+3*x*2,3*x*x+6*x])
for title,expr,expected in [('altura',3*x,6),('base',x+2,4),('región1',3*x*x,12),('región2',6*x,12),('total',3*x*(x+2),24)]:ck('29–30',title,expr.subs(x,2),expected)
chain('31–32','Binomio por polinomio',[(x+1)*(x*x+2*x+3),x*(x*x+2*x+3)+(x*x+2*x+3),x**3+2*x*x+3*x+x*x+2*x+3,x**3+3*x*x+5*x+3])
chain('33–34','Cuatro regiones',[(x+2)*(x+3),x*(x+3)+2*(x+3),x*x+3*x+2*x+6,x*x+5*x+6])
for title,expr,expected in [('lado1',x+2,4),('lado2',x+3,5),('región1',x*x,4),('región2',3*x,6),('región3',2*x,4),('región4',s.Integer(6),6),('área',(x+2)*(x+3),20)]:ck('33–34',title,expr.subs(x,2),expected)
ck(35,'Divisor1',(3*x*x+6*x+9)/1,3*x*x+6*x+9,'identidad')
ck(35,'Divisor3',(3*x*x+6*x+9)/3,x*x+2*x+3,'identidad')
ck(36,'Divisor2',(x+1)/2,x/2+s.Rational(1,2),'identidad')
P=x**3-2*x*x-x+2;D=x-2
ck(38,'Primer cociente,x≠0',x**3/x,x*x,'identidad')
ck(39,'Producto inicial',x*x*D,x**3-2*x*x,'identidad')
ck(40,'Primer resto provisional',P-x*x*D,-x+2,'identidad')
ck(41,'Segundo cociente,x≠0',-x/x,-1,'identidad')
ck(41,'Producto final',-D,-x+2,'identidad')
ck(42,'Residuo final',P-(x*x-1)*D,0,'identidad')
ck(43,'Reconstrucción',D*(x*x-1),P,'identidad')
quot,rem=s.div(P,D,x)
ck('38–43','Cociente por algoritmo independiente',quot,x*x-1)
ck('38–43','Residuo por algoritmo independiente',rem,0)
# Ruffini implementado de forma independiente por Horner.
co=[1,-2,-1,2];out=[s.Integer(co[0])];products=[]
for v in co[1:]:
 products.append(2*out[-1]);out.append(v+products[-1])
for j,(got,expected) in enumerate(zip(products,[2,0,-2])):ck('44–48','Fila productos'+str(j),got,expected)
for j,(got,expected) in enumerate(zip(out,[1,0,-1,0])):ck('44–48','Fila salida'+str(j),got,expected)
ck(45,'b1=−2+2·1',-s.Integer(2)+2*1,0)
ck(46,'b2=−1+2·0',-s.Integer(1)+2*0,-1)
ck(47,'R=2+2(−1)',s.Integer(2)+2*(-1),0)
for lam,P,D,target,first in [(49,x**3+1,x*x-x+1,x+1,x),(53,x**4-1,x**3+x*x+x+1,x-1,x)]:
 q0,r0=s.div(P,D,x)
 ck(str(lam)+'–57','Cociente independiente',q0,target)
 ck(str(lam)+'–57','Residuo independiente',r0,0)
 ck(str(lam)+'–57','Reconstruir identidad',D*target,P,'identidad')
 if lam==49:
  ck(49,'Primer término,x≠0',x**3/x**2,x,'identidad')
  ck(50,'xD',x*D,x**3-x*x+x,'identidad')
  ck(51,'P−xD',P-x*D,x*x-x+1,'identidad')
  ck(51,'Segundo término,x≠0',x*x/x**2,1,'identidad')
  ck(52,'Residuo al reunir cociente',P-(x+1)*D,0,'identidad')
 else:
  ck(54,'Primer término,x≠0',x**4/x**3,x,'identidad')
  ck(54,'xD',x*D,x**4+x**3+x*x+x,'identidad')
  ck(55,'P−xD',P-x*D,-x**3-x*x-x-1,'identidad')
  ck(56,'Segundo término,x≠0',-x**3/x**3,-1,'identidad')
  ck(56,'Producto−D',-D,-x**3-x*x-x-1,'identidad')
  ck(57,'Residuo al reunir cociente',P-(x-1)*D,0,'identidad')
qfun=s.Function('Q')
ck('58–59','Sustituir raíz del divisor',((x-a)*qfun(x)+r).subs(x,a),r,'identidad')
chain(61,'Suma ejercicioA',[(x*x+2*x+1)+(2*x*x-x+3),(1+2)*x*x+(2-1)*x+(1+3),3*x*x+x+4])
P=x**3+2*x+1
chain('63–64','Residuo deP por x−2',[P.subs(x,2),s.Integer(2)**3+2*2+1,s.Integer(8)+4+1,s.Integer(13)])
q0,r0=s.div(P,x-2,x);ck(64,'Residuo por división independiente',r0,13)
ck(64,'Recomponer con residuo13',(x-2)*q0+13,P,'identidad')
chain('66–68','Área de mesa',[(x+2)*(x+3),x*x+5*x+6])
chain('67–68','Evaluar mesa',[s.Integer(2)**2+5*2+6,s.Integer(4)+10+6,s.Integer(20)])
ck(68,'Lados4m y5m',s.Integer(4)*5,20)
assert all(v['coincide'] for v in rows),[v for v in rows if not v['coincide']]
obj=dict(pieza='E-0014-05',laminas_leidas=70,comprobaciones=len(rows),coinciden=len(rows),discrepancias=0,detalle=rows,nota='Las identidades polinomiales valen también en puntos donde un cociente auxiliar no está definido. Tablas/dibujos cotejados por sus valores, no cada píxel; unidades revisadas manualmente. No certifica animaciones.')
Path(__file__).with_name('cuentas.json').write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
print(len(rows))
