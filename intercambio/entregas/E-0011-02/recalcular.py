"""Revisión de cálculos transcritos de los JPG, sin fuente productora ni red.
Requiere SymPy. Escribe solo cuentas.json junto al script.
Los contextos registran hipótesis: no extienden una identidad racional al punto excluido.
"""
from pathlib import Path
import sympy as S
import json,itertools,hashlib
D={c:S.Symbol(c,real=True) for c in 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'}
D.update(sqrt=S.sqrt)
x,a,b,c,m,n=[D[z] for z in ['x','a','b','c','m','n']]
base=Path(__file__).resolve().parent
records=[]
for line in (base/'transcripcion.tsv').read_text().splitlines():
 if not line or line.startswith('#'):continue
 fields=line.split('|');l=int(fields[0]);left=S.sympify(fields[1],locals=D);rights=fields[2].split(';')
 frames=[{}]
 if 64<=l<=66:frames=[{b:m+n,c:m*n/a}]
 if 108<=l<=109:frames=[{b:0}]
 if l==111:frames=[{x:S.sqrt(2)},{x:-S.sqrt(2)}]
 if 125<=l<=128:frames=[{x:4},{x:-6}]
 if len(fields)>3:
  z,val=fields[3].split('=');frames=[{D[z]:S.sympify(val,locals=D)}]
 for j,right in enumerate(rights,1):
  rr=S.sympify(right,locals=D)
  residuals=[S.simplify((left-rr).subs(f,simultaneous=True)) for f in frames]
  rec={'lamina':l,'izquierda':fields[1],'derecha':right,'subpaso_transcrito':j,'contexto':[{str(k):str(v) for k,v in f.items()} for f in frames],'diferencias':[str(v) for v in residuals],'coincide':all(v==0 for v in residuals)}
  records.append(rec)
  assert rec['coincide'],rec
extra=[]
def add(label,ok,details):
 assert bool(ok),label
 extra.append({'prueba':label,'coincide':bool(ok),'evidencia':details})
def eq(label,lhs,rhs):add(label,S.simplify(lhs-rhs)==0,str(S.simplify(lhs-rhs)))
# Figuras: se comprueban números sin presumir que se vio el GIF en movimiento.
for label,vals in [
 ('L10 dos regiones',[(3*2,6),(3*4,12),(3*(2+4),18)]),
 ('L34 y L46 cuadrado',[(3**2,9),(3*2,6),(2*3,6),(2**2,4),((3+2)**2,25),(9+6+6+4,25)]),
 ('L62 primer estado y resultado algebraico',[(2*2,4),(6*2,12),(3*3,9),(12+9,21),(3*(4+3),21)]),
 ('L74 panel',[(2+7,9),(2*9,18),(5*9,45),((2+5)*(2+7),63),(18+45,63)]),
 ('L131 mesa',[(4*4,16),(4*2,8),(4*(4+2),24),(16+8,24)])]:
 for j,(lhs,rhs) in enumerate(vals,1):eq(label+f'/{j}',S.Integer(lhs),S.Integer(rhs))
# Factores completos y conjuntos de ceros: camino independiente.
for poly,roots in [(x*x-2,[-S.sqrt(2),S.sqrt(2)]),(x*x+1,[-S.I,S.I]),(x*(x+2)-24,[-6,4])]:
 add('todos los ceros '+str(poly),set(S.Poly(poly,x).all_roots())==set(roots),[str(z) for z in roots])
 for r in roots:eq('sustitucion '+str((poly,r)),poly.subs(x,r),0)
add('x²+1 irreducible sobre R',S.ask(S.Q.positive(x*x+1)), 'x real: x²≥0, luego x²+1≥1>0; un cuadratico reducible tendría factor lineal y cero real')
add('x²−2 irreducible sobre Q',S.Poly(x*x-2,x,domain=S.QQ).is_irreducible,'cuerpo de coeficientes declarado QQ')
add('x²−2 reducible sobre Q(sqrt2)',not S.Poly(x*x-2,x,extension=S.sqrt(2)).is_irreducible,'extension algebraica contiene sqrt2')
for pol in [x*x-2,x*x+1]:add('grado '+str(pol),S.degree(pol,x)==2,'2; factores no constantes serían ambos lineales')
# División: identidad en dominio restringido y denominador no definido en excluido.
for num,den,ex,res in [(x*x-9,x-3,3,x+3),(x*x-25,x-5,5,x+5)]:
 eq('cancelacion formal '+str(ex),num/den,res)
 add('conservar exclusion '+str(ex),den.subs(x,ex)==0,'el denominador original vale cero; no recuperar el punto excluido')
# Inecuaciones para derivar las exclusiones: comparar conjuntos de soluciones.
for ex in [3,5]:
 target=S.Complement(S.S.Reals,S.FiniteSet(ex))
 for lhs,rhs in [(x-ex,0),(x-ex+ex,0+ex),(x,0+ex),(x,ex)]:
  bad=S.solveset(S.Eq(lhs,rhs),x,domain=S.S.Reals)
  add(f'condicion L116/L123 {lhs} != {rhs}',S.Complement(S.S.Reals,bad)==target,str(target))
# Producto nulo, sin afirmar que una rejilla demuestra el teorema general.
vals=[S.Rational(v,2) for v in range(-6,7)]
add('producto nulo: comprobacion exacta de 169 parejas',all((aa*bb==0)==(aa==0 or bb==0) for aa,bb in itertools.product(vals,vals)), 'prueba general por casos visible L107–109; esta rejilla es comprobación adicional')
eq('raiz de factor lineal',a*(-b/a)+b,0)
eq('raiz racional de rx+s',D['r']*(-D['s']/D['r'])+D['s'],0)
eq('error cuadrado: diferencia correcta',(a+b)**2-(a*a+b*b),2*a*b)
eq('error cubo: diferencia correcta',(a+b)**3-(a**3+b**3),3*a*b*(a+b))
add('contraejemplo a cancelacion de sumando',S.Rational(1+3,1)!=3,'4 != 3')
add('limite inventario n=2',2**3-8==0,'0 paquetes, permitido')
add('dominio inventario n>=2',all(v**3-8>=0 for v in range(2,101)),'control finito 2..100; positividad general por n³>=8 para entero n>=2 revisada a mano')
eq('unir formula general a ejemplo L60',((x+n/a)*(a*x+m)).subs({a:6,m:9,n:8}),(2*x+3)*(3*x+4))
add('mcd',S.gcd(12,18)==6,'6; factor literal mínimo x')
res={'metodo':'transcripcion independiente de JPG y simplificacion simbolica; no OCR ni notas del productor','sympy':S.__version__,'cuentas_transcritas':records,'pruebas_adicionales':extra,'limitaciones':['Los enunciados y las condiciones son leídos a mano; no se cuentan como cuentas numéricas.','Las unidades no se evalúan por este script.','Identidades racionales válidas solo donde existen sus denominadores.','No certifica orden de clics, GIF, editabilidad ni formato HTML.']}
(base/'cuentas.json').write_text(json.dumps(res,ensure_ascii=False,indent=2))
print('Cuentas transcritas',len(records),'coinciden',sum(z['coincide'] for z in records),'pruebas adicionales',len(extra))
# Una propiedad adicional de la primera parte: el ejemplo de grado mostrado.
# Está fuera del contador anterior y se incorpora al resultado persistido.
add('L5 grado de 4x²+3x−7',S.degree(4*x*x+3*x-7,x)==2,'2; coeficiente de x² no nulo')
res['pruebas_adicionales']=extra
(base/'cuentas.json').write_text(json.dumps(res,ensure_ascii=False,indent=2))
print('Total adicional actualizado',len(extra))
