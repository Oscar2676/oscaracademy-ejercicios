import re
import sympy as S
from sympy.parsing.sympy_parser import parse_expr,standard_transformations,implicit_multiplication_application,convert_xor
T=standard_transformations+(implicit_multiplication_application,convert_xor)
D={c:S.Symbol(c, real=True) for c in 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'}
D.update(i=S.I,Delta=S.Symbol('Delta',real=True),f=S.Function('f'),h=S.Function('h'),sqrt=S.sqrt)
def tex(s):
 s=s.strip().replace(r'\cdot','*').replace(r'\,','').replace(r'\Delta','Delta').replace(r'\left','').replace(r'\right','')
 def atom(pos):
  while s[pos].isspace():pos+=1
  if s[pos]=='{':
   level=1;j=pos+1
   while level:
    if s[j]=='{':level+=1
    if s[j]=='}':level-=1
    j+=1
   return s[pos+1:j-1],j
  return s[pos],pos+1
 while r'\frac' in s or r'\sqrt' in s:
  # innermost command first, arguments can still contain ordinary braces
  matches=list(re.finditer(r'\\(frac|sqrt)',s)); m=matches[-1];a,j=atom(m.end())
  if m[1]=='frac':b,j=atom(j);rep=f'(({a})/({b}))'
  else:rep=f'sqrt({a})'
  s=s[:m.start()]+rep+s[j:]
 s=re.sub(r'\\mathrm\{?[ms]\}?','',s)
 s=s.replace('{','(').replace('}',')').replace('[','(').replace(']',')').replace(r'\quad',' ').replace('is','i*s')
 s=re.sub(r'i\s+sqrt', 'i*sqrt',s)
 s=re.sub(r'\\\s+', ' ',s)
 # h is scalar except h(...)
 d=dict(D)
 if not re.search(r'h\s*\(',s):d['h']=S.Symbol('h',real=True)
 return parse_expr(s,local_dict=d,transformations=T)
from pathlib import Path
import json,hashlib,itertools
BASE=Path(__file__).resolve().parents[3]
SRC=BASE/'intercambio/fuentes/laminas/ecuaciones-cuadraticas-rev05/formulas.tex'
x,a,b,c,u,v,s,k,d,m,n,t,L=[D[z] for z in ['x','a','b','c','u','v','s','k','d','m','n','t','L']]
h=S.Symbol('h',real=True);Delta=D['Delta']
sp=S.Symbol('s',positive=True)
def frames(l):
 base={}
 roots=[None]; var=x; coef=None
 if l==16:base={v:0}
 if l==117:base={h:-b/(2*a),k:-(b*b-4*a*c)/(4*a)}
 if 6<=l<=20:roots=[2,3];coef=(1,-5,6)
 if 9<=l<=10:roots=[3,S.Rational(1,2)];coef=(2,-7,3)
 if 21==l:roots=[0,4]
 if 23<=l<=25:base={s:sp,k:sp**2};roots=[sp,-sp];var=u
 if 28<=l<=29:base={m:-3,n:-4}
 if 30<=l<=33:roots=[0,4]
 if 34<=l<=40:roots=[3,4]
 if 41<=l<=43:roots=[2,-2]
 if 44<=l<=48:roots=[5,-8]
 if l==49:roots=[5]
 if 54<=l<=58:roots=[1,-7]
 if 63<=l<=69:roots=[(-b+e*S.sqrt(b*b-4*a*c))/(2*a) for e in [-1,1]]
 if 70<=l<=74:coef=(1,-4,3);roots=[1,3]
 if 75<=l<=76:coef=(1,-4,4);roots=[2]
 if 77<=l<=79:coef=(1,-4,5);roots=[2+S.I,2-S.I]
 if l==80:roots=[S.sqrt(2),-S.sqrt(2)]
 if 82<=l<=85:base={s:sp,d:sp**2};var=u;roots=[S.I*sp,-S.I*sp]
 if 86<=l<=88:base={Delta:-d};roots=[(-b+e*S.I*S.sqrt(d))/(2*a) for e in [-1,1]]
 if 89<=l<=96:coef=(2,-7,3);roots=[3,S.Rational(1,2)]
 if 97<=l<=103:roots=[-1+2*S.I,-1-2*S.I]
 if 104<=l<=111:coef=(-1,6,7);var=t;roots=[-1,7] if l<108 else [7]
 if 118<=l<=120:coef=(1,-5,6);base={h:S.Rational(5,2),k:S.Rational(-1,4)}
 if 125<=l<=126:roots=[h+S.sqrt(-k/a),h-S.sqrt(-k/a)]
 if 129<=l<=136:base={a:-1,h:1,k:4};roots=[3,-1]
 if 137<=l<=139:roots=[S.sqrt(2),-S.sqrt(2)]
 if 140<=l<=151:roots=[3,7];base={L:10-x,D['P']:20}
 if coef:base.update(dict(zip([a,b,c],map(S.sympify,coef))))
 if not 86<=l<=88:base[Delta]=b*b-4*a*c
 if 63<=l<=69:base.update({S.Symbol('x_1'):(-b+S.sqrt(b*b-4*a*c))/(2*a),S.Symbol('x_2'):(-b-S.sqrt(b*b-4*a*c))/(2*a)})
 if 70<=l<=74:base.update({S.Symbol('x_1'):3,S.Symbol('x_2'):1})
 if 89<=l<=96:base.update({S.Symbol('x_1'):3,S.Symbol('x_2'):S.Rational(1,2)})
 if 107<=l<=108:base.update({S.Symbol('t_1'):-1,S.Symbol('t_2'):7})
 out=[]
 for root in roots:
  sub=dict(base)
  if root is not None:sub[var]=S.sympify(root)
  out.append(sub)
 return out

def normalize(expr,l,sub):
 if l<113 or l>120:
  func=x*x-5*x+6
 else:func=a*x*x+b*x+c
 if 121<=l<=126 or l==155:func=a*(x-h)**2+k
 expr=expr.replace(lambda e:e.func==D['f'],lambda e:func.subs(x,e.args[0]))
 expr=expr.replace(lambda e:e.func==D['h'],lambda e:-(e.args[0]**2)+6*e.args[0]+7)
 # apply definitions, then variable values, including variables inside definitions
 for _ in range(3):expr=expr.subs(sub,simultaneous=True)
 return S.simplify(expr)

# Definitions, hypotheses, readings and inequalities are mathematical statements,
# not numerical accounts. Reviewed manually; independent assertions below cover laws.
manual_slides={3,4,5,14,15,26,27,81,121,122,128,152,153,155}
manual_lines={
 (8,1):'forma general y restricciones: no es identidad para todo x',
 (23,1):'hipótesis u²=k con k>0',
 (66,1):'definición del discriminante',
 (70,1):'implicación de positividad; prueba por orden',
 (75,1):'caso Delta=0; formula repetida',
 (77,1):'imposibilidad real, no cuenta',
 (79,2):'positividad de cuadrado más uno',
 (80,1):'equivalencia de conjuntos solución: comprobada abajo',
 (80,2):'hipótesis coeficientes racionales y discriminante positivo',
 (82,1):'definición s=sqrt(d)>0',
 (86,1):'hipótesis Delta<0 y definición d=-Delta',
 (6,2):'dominio real',
 (140,1):'perimetro y positividad: ecuacion comprobada abajo',
 (141,3):'dominio 0<x<10',
 (149,2):'3 y 7 estan en el intervalo abierto',
 (154,1):'raiz cuadrada y valor absoluto, probada por casos antes',
}
records=[];slide=0;idx=0
for line in SRC.read_text().splitlines():
 mt=re.match(r'%% Lámina (\d+)',line)
 if mt:slide=int(mt[1]);idx=0;continue
 if not line or line.startswith('%'):continue
 idx+=1;rec={'lamina':slide,'paso_fuente':idx,'latex':line}
 if slide in manual_slides or (slide,idx) in manual_lines:
  rec.update(estado='teoria_revisada_a_mano',motivo=manual_lines.get((slide,idx),'definicion, lectura, hipótesis o demostración por casos'))
 else:
  try:
   # Remove units only for numeric audit. Dimensional consistency separately reported.
   line=line.replace(r'\,','')
   line=re.sub(r'\\mathrm\{[^}]+\}(?:\^2)?','',line)
   line=re.sub(r'\\mathrm [ms](?:\^2)?','',line)
   line=re.sub(r'\\quad\([^)]*\\(?:ne|ge|in)[^)]*\)','',line)
   line=re.split(r',\\quad[^=]*\\(?:ne|in|ge|gt)',line)[0]
   # Logical 'or' is union of alternatives, not both equalities at once.
   alternatives=re.split(r'\\quad\\text\{o\}\\quad',line)
   # Remove condition x>0 without losing accompanying equation.
   alternatives=[re.sub(r'^[^=]*>0,\\quad','',z) for z in alternatives]
   checks=[]
   for sub in frames(slide):
    signs=[]
    for sign in [1,-1]:
     opts=[]
     for alt in alternatives:
      alt=alt.replace(r'\pm','+' if sign==1 else '-')
      pieces=re.split(r',\\?\s*quad|,\s*',alt)
      truths=[]
      for piece in pieces:
       if not piece.strip():continue
       if re.search(r'\\(?:in|ne|ge|le|Long)|[<>|]',piece):raise ValueError('relacion logica requiere inspeccion')
       eq=piece.split('=')
       vals=[normalize(tex(q),slide,sub) for q in eq]
       if len(vals)>1:truths.extend(S.simplify(p-vals[0])==0 for p in vals[1:])
       else:
        target=7 if 59<=slide<=62 else 0
        truths.append(S.simplify(vals[0]-target)==0)
      opts.append(all(truths))
     signs.append(any(opts))
    # plus/minus should cover both solution values; for a symbolic x only one sign may match.
    checks.append(any(signs))
   rec.update(estado='coincide' if all(checks) else 'revisar',casos=len(checks))
  except Exception as e:rec.update(estado='parser_pendiente',motivo=str(e)[:180])
 records.append(rec)
# Independent symbolic proofs and recomputation of solution sets and coordinates.
extra=[]
def check(label,lhs,rhs=0):
 ok=S.simplify(lhs-rhs)==0
 extra.append({'prueba':label,'coincide':bool(ok),'diferencia':str(S.simplify(lhs-rhs))})
 assert ok,(label,lhs,rhs)
for p,q in [((x-2)*(x-3),x*x-5*x+6),((x-3)*(x-4),x*x-7*x+12),((x+8)*(x-5),x*x+3*x-40),((x-3)*(x-7),x*x-10*x+21),((u-s)*(u+s),u*u-s*s),((u+v)**2,u*u+2*u*v+v*v),((u-S.I*s)*(u+S.I*s),u*u+s*s)]:check('identidad '+str(p),p,q)
P=a*x*x+b*x+c
check('completar cuadrado general',(2*a*x+b)**2-(b*b-4*a*c),4*a*P)
check('forma de vertice',a*(x+b/(2*a))**2-(b*b-4*a*c)/(4*a),P)
for sign in [-1,1]:check('formula general rama '+str(sign),P.subs(x,(-b+sign*S.sqrt(b*b-4*a*c))/(2*a)))
for poly,roots in [(x*x-5*x+6,[2,3]),(2*x*x-7*x+3,[S.Rational(1,2),3]),(x*(x-4),[0,4]),(2*x*x-8*x,[0,4]),(x*x-7*x+12,[3,4]),(3*x*x-12,[-2,2]),(x*(x+3)-40,[-8,5]),(x*x+6*x-7,[-7,1]),(x*x-4*x+3,[1,3]),(x*x-4*x+4,[2]),(x*x-4*x+5,[2-S.I,2+S.I]),(x*x+2*x+5,[-1-2*S.I,-1+2*S.I]),(-x*x+6*x+7,[-1,7]),(-(x-1)**2+4,[-1,3]),(x*x-2,[-S.sqrt(2),S.sqrt(2)]),(x*(10-x)-21,[3,7])]:
 assert set(S.Poly(poly,x).all_roots())==set(roots)
 extra.append({'prueba':'conjunto completo '+str(poly),'coincide':True,'raices':[str(r) for r in roots]})
 for root in roots:check(str(poly)+' en '+str(root),poly.subs(x,root))
for poly,points in [(x*x-5*x+6,[(0,6),(2,0),(3,0),(S.Rational(5,2),S.Rational(-1,4))]),(x*x-4*x+3,[(1,0),(3,0),(2,-1)]),(x*x-4*x+4,[(2,0)]),(x*x-4*x+5,[(2,1)]),(x*x+2*x+5,[(-1,4)]),(-x*x+6*x+7,[(0,7),(3,16),(7,0)]),(-(x-1)**2+4,[(-1,0),(3,0),(1,4)]),(x*x-2,[(0,-2),(-S.sqrt(2),0),(S.sqrt(2),0)]),(x*(10-x),[(0,0),(10,0),(3,21),(7,21),(5,25)]),((x-2)**2-1,[(0,3),(1,0),(2,-1),(3,0),(4,3)])]:
 for xx,yy in points:check('punto '+str((poly,xx,yy)),poly.subs(x,xx),yy)
check('simetria',a*((h+d)-h)**2+k,a*((h-d)-h)**2+k)
check('relacion cortes discriminante',-(-(b*b-4*a*c)/(4*a))/a,(b*b-4*a*c)/(4*a*a))
out={'fuente_sha256':hashlib.sha256(SRC.read_bytes()).hexdigest(),'lineas_fuente':records,'pruebas_independientes':extra}
Path(__file__).with_name('cuentas.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
from collections import Counter
print(Counter(r['estado'] for r in records),'pruebas independientes',len(extra))
for rec in records:
 if rec['estado'] in ['revisar','parser_pendiente']:print(rec)
