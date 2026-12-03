"""Revisión de57 JPG. Python3+SymPy; solo escribe cuentas.json."""
from pathlib import Path
import sympy as s
import json
x,b=s.symbols('x b',real=True);a=s.Symbol('a',real=True,nonzero=True);kn=s.Symbol('k_menos_2',real=True,nonzero=True)
rows=[]
def ck(lam,title,L,R,kind='cuenta / identidad'):
 ok=L==R
 if not ok:
  try:ok=s.simplify(L-R)==0
  except (TypeError,AttributeError):ok=False
 rows.append(dict(lamina=str(lam),tipo=kind,cuenta=title,obtenido=str(L),esperado=str(R),coincide=bool(ok)))
def eqs(lam,title,pairs,target,domain=s.S.Reals):
 for j,(L,R) in enumerate(pairs):ck(lam,title+f' paso{j+1}',s.solveset(s.sympify(L)-s.sympify(R),x,domain=domain),target,'conjunto solución exacto')
def chain(lam,title,V):
 for j in range(len(V)-1):ck(lam,title+f' paso{j+1}',V[j],V[j+1])
eqs('4–8','Factor negativo',[(-2*(x-3),8),((-2)*x+(-2)*(-3),8),(-2*x+6,8),(-2*x+6-6,8-6),(-2*x,8-6),(-2*x,2),(-2*x/(-2),s.Rational(2,-2)),(x,s.Rational(2,-2)),(x,-1)],s.FiniteSet(-1))
chain('9–10','Comprobación negativo',[-2*(-s.Integer(1)-3),-2*(-s.Integer(4)),s.Integer(8)])
eqs('11–15','Variables ambos miembros',[(4*x+3,2*x+11),(4*x+3-2*x,2*x+11-2*x),(4*x+3-2*x,11),(2*x+3,11),(2*x+3-3,11-3),(2*x,11-3),(2*x,8),(2*x/2,s.Rational(8,2)),(x,s.Rational(8,2)),(x,4)],s.FiniteSet(4))
ck('15 adicional','Comprobar original izquierda',(4*x+3).subs(x,4),19)
ck('15 adicional','Comprobar original derecha',(2*x+11).subs(x,4),19)
eqs('16–20','Racionales',[(x/2+x/3,5),(6*(x/2+x/3),6*5),(6*x/2+6*x/3,6*5),(3*x+6*x/3,6*5),(3*x+2*x,6*5),(3*x+2*x,30),(5*x,30),(5*x/5,s.Rational(30,5)),(x,s.Rational(30,5)),(x,6)],s.FiniteSet(6))
ck('16 adicional','Denominador común',s.ilcm(2,3),6)
chain('20 adicional','Comprobación racional',[s.Rational(6,2)+s.Rational(6,3),s.Integer(3)+2,s.Integer(5)])
d=s.S.Reals-s.FiniteSet(1)
eqs('21–26','Denominador variable',[(6/(x-1),3),((x-1)*6/(x-1),3*(x-1)),(6,3*(x-1)),(6,3*x-3*1),(6,3*x-3),(6+3,3*x-3+3),(6+3,3*x),(9,3*x),(s.Rational(9,3),3*x/3),(s.Rational(9,3),x),(3,x),(x,3)],s.FiniteSet(3),d)
chain('26 adicional','Comprobar cociente',[s.Integer(6)/(3-1),s.Rational(6,2),s.Integer(3)])
ck('26 adicional','Solución admisible',d.contains(3),s.S.true)
eqs('27–28','Identidad',[(2*(x+1),2*x+2),(2*x+2*1,2*x+2),(2*x+2,2*x+2)],s.S.Reals)
eqs('29–31','Contradicción',[(2*(x+1),2*x+5),(2*x+2*1,2*x+5),(2*x+2,2*x+5),(2*x+2-2*x,2*x+5-2*x),(2,2*x+5-2*x),(2,5)],s.S.EmptySet)
eqs('32–33','a no nulo',[(a*x,b),(a*x/a,b/a),(x,b/a)],s.FiniteSet(b/a))
ck('33 adicional','Sustituir solución universal',a*(b/a),b)
eqs(34,'a0 b0',[(0*x,0)],s.S.Reals)
bn=s.Symbol('b_no_nulo',real=True,nonzero=True)
eqs(34,'a0 b no nulo',[(0*x,bn)],s.S.EmptySet)
eqs('35–36','k≠2, k_menos_2≠0',[(kn*x,6),(kn*x/kn,6/kn),(x,6/kn)],s.FiniteSet(6/kn))
eqs('36–37','k=2',[(s.Integer(2-2)*x,6),(0*x,6),(0,6)],s.S.EmptySet)
ck('36 adicional','k3 da x6',6/s.Integer(3-2),6)
ck('36 adicional','k3 comprobación',(3-2)*6,6)
eqs('38–40','Ejercicio A',[(3*(x+2),21),(3*(x+2)/3,s.Rational(21,3)),(x+2,s.Rational(21,3)),(x+2,7),(x+2-2,7-2),(x,7-2),(x,5)],s.FiniteSet(5))
chain('41–42','A comprobación',[3*(s.Integer(5)+2),3*s.Integer(7),s.Integer(21)])
d2=s.S.Reals-s.FiniteSet(-2)
eqs('43–48','Ejercicio B',[(8/(x+2),2),((x+2)*8/(x+2),2*(x+2)),(8,2*(x+2)),(8,2*x+2*2),(8,2*x+4),(8-4,2*x+4-4),(8-4,2*x),(4,2*x),(s.Rational(4,2),2*x/2),(s.Rational(4,2),x),(2,x),(x,2)],s.FiniteSet(2),d2)
chain('49–50','B comprobación',[s.Integer(8)/(2+2),s.Rational(8,4),s.Integer(2)])
ck('50 adicional','B admisible',d2.contains(2),s.S.true)
eqs('51–54','C precio, x representa p',[(3*x+1200,10200),(3*x+1200-1200,10200-1200),(3*x,10200-1200),(3*x,9000),(3*x/3,s.Rational(9000,3)),(x,s.Rational(9000,3)),(x,3000)],s.FiniteSet(3000))
chain('54–55','C comprobación',[3*s.Integer(3000)+1200,s.Integer(9000)+1200,s.Integer(10200)])
ck('55 adicional','Precio positivo',s.Integer(3000)>0,s.S.true)
assert all(z['coincide'] for z in rows),[z for z in rows if not z['coincide']]
Path(__file__).with_name('cuentas.json').write_text(json.dumps(dict(pieza='E-0014-17',laminas_leidas=57,comprobaciones=len(rows),coinciden=len(rows),discrepancias=0,detalle=rows,nota='Conjuntos exactos bajo dominios. Contradicciones intencionales no son errores del autor. Parámetros no nulos y cero separados, adicionales identificados. No certifica reproducción.'),ensure_ascii=False,indent=2)+'\n')
print(len(rows))
