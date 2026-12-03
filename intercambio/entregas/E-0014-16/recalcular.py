"""Revisión independiente de54 JPG; Python3+SymPy. Solo escribe cuentas.json."""
from pathlib import Path
import sympy as s
import json
x,y,x1,x2,y1,y2,m,n,A,C=s.symbols('x y x1 x2 y1 y2 m n A C',real=True)
B=s.Symbol('B',real=True,nonzero=True);An=s.Symbol('An',real=True,nonzero=True);dx=s.Symbol('dx',real=True,nonzero=True)
rows=[]
def ck(lam,title,L,R,kind='identidad / cuenta'):
 ok=L==R
 if isinstance(L,list) and isinstance(R,list) and len(L)==len(R):ok=all(s.simplify(a-b)==0 for a,b in zip(L,R))
 if not ok:
  try:ok=s.simplify(L-R)==0
  except (TypeError,AttributeError):ok=False
 rows.append(dict(lamina=str(lam),tipo=kind,cuenta=title,obtenido=str(L),esperado=str(R),coincide=bool(ok)))
def chain(lam,title,V):
 for j in range(len(V)-1):ck(lam,title+f' paso{j+1}',V[j],V[j+1])
def eqs(lam,title,pairs,target,var=y):
 for j,(L,R) in enumerate(pairs):ck(lam,title+f' ecuación{j+1}',s.solve(s.Eq(L,R),var),[target],'solución exacta, con condiciones indicadas')
chain('4–5','Ordenada al origen',[(m*x+n).subs(x,0),m*s.Integer(0)+n,s.Integer(0)+n,n])
chain('6–8','Restar y factorizar',[(m*x2+n)-(m*x1+n),m*x2+n-m*x1-n,m*x2-m*x1,m*(x2-x1)])
chain('8–9','Dividir por diferencia no nula',[(m*(x1+dx)+n-(m*x1+n))/dx,m*dx/dx,m])
ck(10,'Multiplicar razón por diferencia',(y-y1)/(x-x1)*(x-x1),y-y1,'identidad para x≠x1')
ck(11,'Simetría de punto pendiente',s.solve(s.Eq(m*(x-x1),y-y1),y),[m*(x-x1)+y1])
ck('11 adicional','Punto conocido incluido',(m*(x-x1)+y1).subs(x,x1),y1,'sin usar cociente en x=x1')
chain('12–14','Pendiente por gráfico',[s.Rational(6-2,2-0),s.Integer(4)/(2-0),s.Rational(4,2),s.Integer(2)])
ck(15,'Sustituir m2,n2',(m*x+n).subs({m:2,n:2}),2*x+2)
for xx,yy in [(0,2),(2,6)]:ck('12–15','Punto de figura'+str(xx),(2*x+2).subs(x,xx),yy,'figura')
eqs('16–19','Punto(1,3),m2',[(y-3,2*(x-1)),(y-3,2*x-2*1),(y-3,2*x-2),(y-3+3,2*x-2+3),(y,2*x-2+3),(y,2*x+1)],2*x+1)
for xx,yy in [(0,1),(1,3)]:ck('16–19','Punto figura'+str(xx),(2*x+1).subs(x,xx),yy,'figura')
eqs('20–22','Forma estándar',[(y,2*x+1),(y-2*x,2*x+1-2*x),(y-2*x,1),(-2*x+y,1)],2*x+1)
eqs('23–26','Corte vertical estándar',[(2*0+3*y,12),(0+3*y,12),(3*y,12),(3*y/3,s.Rational(12,3)),(y,s.Rational(12,3)),(y,4)],s.Integer(4))
eqs('26–29','Corte horizontal estándar',[(2*x+3*0,12),(2*x+0,12),(2*x,12),(2*x/2,s.Rational(12,2)),(x,s.Rational(12,2)),(x,6)],s.Integer(6),x)
for xx,yy in [(0,4),(6,0)]:ck('23–29','Punto estándar'+str(xx),2*xx+3*yy,12,'figura / comprobación')
eqs('30–35','Despeje general B≠0',[(A*x+B*y+C,0),(A*x+B*y+C-C,-C),(A*x+B*y,-C),(A*x+B*y-A*x,-C-A*x),(B*y,-C-A*x),(B*y,-A*x-C),(B*y/B,(-A*x-C)/B),(y,(-A*x-C)/B),(y,-A*x/B-C/B),(y,(-A/B)*x-C/B)],-A*x/B-C/B)
eqs('36–38','Vertical B=0,A≠0',[(An*x+C,0),(An*x+C-C,-C),(An*x,-C),(An*x/An,-C/An),(x,-C/An)],-C/An,x)
ck('38 adicional','Ambos coeficientes0,C0',s.solveset(0*x,x,domain=s.S.Reals),s.S.Reals,'caso identidad')
ck('38 adicional','Ambos coeficientes0,C1',s.solveset(0*x+1,x,domain=s.S.Reals),s.S.EmptySet,'caso contradicción')
chain('39–40','m con A3,B−2',[-s.Rational(3,-2),s.Rational(3,2)])
chain(41,'n con C6,B−2',[-s.Rational(6,-2),s.Integer(3)])
ck('39–41','Ecuación figura',s.solve(s.Eq(3*x-2*y+6,0),y),[s.Rational(3,2)*x+3])
for xx,yy in [(0,3),(2,6)]:ck('39–41','Punto figura'+str(xx),(s.Rational(3,2)*x+3).subs(x,xx),yy,'figura')
eqs('42–45','Ejercicio A',[(y-2,3*(x-1)),(y-2,3*x-3*1),(y-2,3*x-3),(y-2+2,3*x-3+2),(y,3*x-3+2),(y,3*x-1)],3*x-1)
ck('45 adicional','A comprobar punto',(3*x-1).subs(x,1),2,'comprobación no desarrollada en pieza')
ck('45 adicional','A pendiente cualquier par',((3*(x1+dx)-1)-(3*x1-1))/dx,3,'universal dx≠0')
chain('46–48','B pendiente',[s.Rational(6-2,2-0),s.Integer(4)/(2-0),s.Rational(4,2),s.Integer(2)])
ck(49,'B sustituir m y n',(m*x+n).subs({m:2,n:2}),2*x+2)
chain('49–50','B comprobar segundo punto',[2*s.Integer(2)+2,s.Integer(4)+2,s.Integer(6)])
ck('50 adicional','B comprobar primero',(2*x+2).subs(x,0),2)
chain('51–52','C costo',[(800*x+2000).subs(x,5),800*s.Integer(5)+2000,s.Integer(4000)+2000,s.Integer(6000)])
ck('52 adicional','C base',s.Integer(800)*0+2000,2000,'distancia no negativa')
ck('52 adicional','C pendiente por km',((800*(x1+dx)+2000)-(800*x1+2000))/dx,800,'pesos/km, pares admisibles')
assert all(z['coincide'] for z in rows),[z for z in rows if not z['coincide']]
Path(__file__).with_name('cuentas.json').write_text(json.dumps(dict(pieza='E-0014-16',laminas_leidas=54,comprobaciones=len(rows),coinciden=len(rows),discrepancias=0,detalle=rows,nota='Conjuntos/soluciones exactas, identidades bajo divisores no nulos y puntos de figuras. Adicionales identificados; no certifica reproducción.'),ensure_ascii=False,indent=2)+'\n')
print(len(rows))
