"""Recálculo independiente. Ejecutar desde la raíz con Python + SymPy.
Un caso es una matriz completa, una identidad o un resultado contextual, no cada signo igual.
No evalúa tipografía, didáctica ni todos los estados continuos de las animaciones.
"""
from pathlib import Path
from itertools import permutations
from fractions import Fraction
import json,hashlib
import sympy as s
root=Path(__file__).resolve().parents[3];out=Path(__file__).parent
x,k,t,a,b,c,d,e,f,g,h,i=s.symbols('x k t a b c d e f g h i',real=True)
results={}
def check(H,name,got,want):
 diff=got-want if not isinstance(got,s.MatrixBase) else got-want
 ok=all(s.simplify(z)==0 for z in diff) if isinstance(diff,s.MatrixBase) else s.simplify(diff)==0
 results.setdefault(H,[]).append(dict(caso=name,obtenido=str(got),esperado=str(want),coincide=bool(ok)))
 assert ok,(H,name,got,want)
def leibniz(M):
 n=M.rows; total=0
 for p in permutations(range(n)):
  inv=sum(p[j]>p[l] for j in range(n) for l in range(j+1,n));total+=(-1)**inv*s.prod(M[j,p[j]] for j in range(n))
 return s.expand(total)
def det(H,name,rows,want):
 M=s.Matrix(rows); D=leibniz(M);assert s.simplify(D-M.det())==0
 check(H,name,D,s.sympify(want))
 return M
# H01: encabezado, ejemplos, ejercicios y las identidades del área.
for name,M,v in [('encabezado',[[3,1],[1,2]],5),('E1',[[3,5],[2,4]],2),('E2',[[-2,3],[4,-1]],-10),('E3',[[6,9],[4,6]],0),('E4',[[x,2],[3,x-1]],x*x-x-6),('A',[[5,-2],[3,4]],26),('B',[[k,4],[9,k]],k*k-36),('C',[[30,10],[10,40]],1100)]:det('H01',name,M,v)
check('H01','resta geométrica',(a+b)*(c+d)-2*b*c-a*c-b*d,a*d-b*c)
check('H01','identidad de Gram',(a*a+c*c)*(b*b+d*d)-(a*b+c*d)**2,(a*d-b*c)**2)
check('H01','raíces E4',s.prod([x-3,x+2]),x*x-x-6)
check('H01','raíces B',(k-6)*(k+6),k*k-36)
# H02 y H03, los seis productos y sus menores quedan recalculados por Leibniz.
for H,items in {
'H02':[('E1',[[1,2,3],[0,4,5],[1,0,6]],22),('E2',[[2,-1,0],[3,1,-2],[-1,4,5]],39),('E3',[[2,5,-1],[0,3,4],[0,0,-2]],-12),('E4',[[x,1,0],[2,x,1],[0,1,1]],x*x-x-2),('A',[[3,0,2],[1,-1,4],[2,1,0]],-6),('B',[[1,2,3],[4,5,6],[7,8,9]],0),('C',[[40,10,5],[0,30,5],[0,0,20]],24000),('volumen dinámico',[[2,1,s.Rational(1,2)],[0,2,s.Rational(1,2)],[0,0,h]],4*h)],
'H03':[('E1',[[1,2,3],[0,4,5],[1,0,6]],22),('E2',[[2,-1,0],[3,1,-2],[-1,4,5]],39),('E3',[[s.Rational(1,2),1,0],[2,4,1],[0,6,2]],-3),('E4',[[x,1,1],[1,x,1],[1,1,2]],2*x*x-2*x),('A',[[2,0,1],[1,3,-1],[0,4,2]],24),('B',[[k,2,0],[2,k,0],[1,1,3]],3*k*k-12),('C',[[30,0,10],[0,20,10],[10,5,40]],20500)]}.items():
 for name,rows,v in items:det(H,name,rows,v)
check('H02','litros C',s.Rational(24000,1000),24);check('H03','litros C',s.Rational(20500,1000),s.Rational(41,2))
M=s.Matrix([[a,b,c],[d,e,f],[g,h,i]])
check('H03','Sarrus simbólico',leibniz(M),a*e*i+b*f*g+c*d*h-c*e*g-a*f*h-b*d*i)
# H04 propiedades y operaciones.
for name,rows,v in [('base',[[2,1],[1,2]],3),('intercambio',[[1,2],[2,1]],-3),('factor',[[10,5],[1,2]],15),('sumar múltiplo',[[6,9],[1,2]],3),('iguales',[[2,1],[2,1]],0),('ceros',[[0,0],[1,2]],0),('proporcionales',[[2,1],[6,3]],0),('suma fila',[[5,5],[1,2]],5),('segundo sumando',[[3,4],[1,2]],2),('triangular',[[2,1],[0,2]],4),('toda por cinco',[[10,5],[5,10]],75),('intercambio 3',[[0,4,5],[1,2,3],[1,0,6]],-22),('E1',[[1,2,3],[2,5,8],[3,8,14]],1),('E2',[[6,9,12],[1,2,3],[2,1,5]],15),('E3a',[[2,-1,3],[4,-2,6],[7,0,1]],0),('E3b',[[1,2,3],[4,5,6],[5,7,9]],0),('A',[[1,3,2],[2,7,5],[-1,-2,1]],2),('C plano',[[8,3],[2,6]],42),('C terreno',[[40,15],[10,30]],1050)]:det('H04',name,rows,v)
for n,got,want in [('E4a',-2*5,-10),('E4c',2**3*5,40),('Bi',-1*-4*5,20),('Bii',3**3*-4,-108)]:check('H04',n,s.Integer(got),want)
check('H04','vivo',(2*k)*(2+t)-k*(1+2*t),3*k)
# H05 traspuestas comprobadas mediante matrices reconstruidas.
for name,rows,v in [('E1',[[3,5],[2,4]],2),('E2',[[1,2,3],[0,4,5],[1,0,6]],22),('E3',[[1,2,2],[3,1,6],[2,5,4]],0),('E4',[[0,2,-1],[-2,0,3],[1,-3,0]],0),('A',[[1,0,2],[3,1,0],[0,2,1]],13),('C',[[30,20],[10,25]],550)]:
 M=det('H05',name,rows,v);check('H05',name+' traspuesta',leibniz(M.T),v)
check('H05','Bii',s.Integer(2**3*7),56);check('H05','Biii',s.Integer(-7),-7);check('H05','C baldosas',s.Rational(110000,550),200)
# H06 productos en ambos órdenes, inversión, potencias y vida cotidiana.
for name,A,B,expected in [('encabezado',[[1,2],[3,4]],[[2,0],[1,3]],[[4,6],[10,12]]),('animación',[[1,-1],[1,1]],[[2,1],[0,1]],[[2,0],[2,2]]),('E3',[[1,2,3],[0,4,5],[1,0,6]],[[2,5,-1],[0,3,4],[0,0,-2]],[[2,11,1],[0,12,6],[2,5,-13]]),('A',[[2,1],[1,3]],[[1,-1],[2,4]],[[4,2],[7,11]])]:
 A=s.Matrix(A);B=s.Matrix(B);check('H06',name+' producto',A*B,s.Matrix(expected));check('H06',name+' determinantes',leibniz(A*B),leibniz(A)*leibniz(B))
A=s.Matrix([[1,2],[3,4]]);B=s.Matrix([[2,0],[1,3]]);check('H06','BA',B*A,s.Matrix([[2,4],[10,14]]))
A=s.Matrix([[3,5],[2,4]]);C=s.Matrix([[2,s.Rational(-5,2)],[-1,s.Rational(3,2)]])
check('H06','inversa',A*C,s.eye(2));check('H06','det inversa',C.det(),s.Rational(1,2));check('H06','cubo', (A**3).det(),8)
for n,got,want in [('Bi',3*-2,-6),('Bii',3**2*-2,-18),('Biii',2**3*-6,-48),('Biv',-2*3,-6)]:check('H06',n,s.Integer(got),want)
B=s.diag(4,3);A=s.Matrix([[1,s.Rational(1,2)],[0,1]]);MM=s.diag(2,2)
check('H06','C producto',MM*A*B,s.Matrix([[8,3],[0,6]]));check('H06','C vinilo metros cuadrados',s.Rational(50*48,10000),s.Rational(6,25))
A=s.Matrix([[a,b],[c,d]]);B=s.Matrix([[e,f],[g,h]]);check('H06','teorema simbólico',leibniz(A*B),leibniz(A)*leibniz(B))
# H07 índices: genera cada entrada, además de diagonales.
for name,func,expected in [('E2',lambda u,v:u+2*v,[[3,5],[4,6]]),('E3',lambda u,v:u*v,[[1,2,3],[2,4,6],[3,6,9]]),('E4',lambda u,v:u+v if u<=v else 0,[[2,3,4],[0,4,5],[0,0,6]]),('B',lambda u,v:2*u-v,[[1,0,-1],[3,2,1],[5,4,3]]),('C',lambda u,v:3*(u-1)+v,[[1,2,3],[4,5,6],[7,8,9]])]:
 n=len(expected);M=s.Matrix(n,n,lambda u,v:func(u+1,v+1));check('H07',name+' tabla',M,s.Matrix(expected));check('H07',name+' determinante',leibniz(M),{'E2':-2,'E3':0,'E4':48,'B':0,'C':0}[name])
for n,got,want in [('A suma',4+7+8,19),('A producto',-3*7*5,-105),('C fila',7+8+9,24),('C columna',1+4+7,12),('C diagonal',1+5+9,15)]:check('H07',n,s.Integer(got),want)
# H08 resolver por eliminación y por determinantes por separado.
for name,rows,rhs,expected in [('E1',[[2,1],[1,3]],[5,5],[2,1]),('E2',[[3,-2],[5,4]],[4,3],[1,s.Rational(-1,2)]),('E3',[[1,1,1],[2,-1,1],[1,2,-1]],[6,3,2],[1,2,3]),('A',[[4,3],[2,-1]],[10,0],[1,2]),('C',[[3,2],[2,5]],[5400,6900],[1200,900])]:
 A=s.Matrix(rows);rhs=s.Matrix(rhs);sol=A.inv()*rhs;check('H08',name+' solución',sol,s.Matrix(expected))
 for j in range(A.cols):
  R=A.copy();R[:,j]=rhs;check('H08',name+f' Cramer {j+1}',leibniz(R),leibniz(A)*sol[j])
 check('H08',name+' sustitución',A*sol,rhs)
A=s.Matrix([[k,1],[1,k]]);sol=s.ones(2,1)/(k+1);check('H08','B sustitución',A*sol,s.ones(2,1));check('H08','B determinante',leibniz(A),(k-1)*(k+1))
check('H08','E4 contradicción',s.Integer(2*5-7),3)
# H10 valores y contraejemplos.
for name,rows,v in [('encabezado',[[3,1],[2,4]],10),('E1',[[5,2],[3,4]],14),('E2',[[1,4],[2,3]],-5),('E3D',[[2,1,0],[0,3,5],[0,0,-1]],-6),('E4',[[1,2],[3,4]],-2),('E4 triple',[[3,6],[9,12]],-18),('A',[[-2,5],[1,3]],-11),('Bi',[[0,1],[1,0]],-1),('Biv',[[1,0],[0,1]],1),('Bii',[[2,1],[1,1]],1),('C',[[1800,1200],[2100,1400]],0)]:det('H10',name,rows,v)
check('H10','C proporcional',s.Rational(7,6)*s.Matrix([[1800,1200]]),s.Matrix([[2100,1400]]))
# H11 escala, vértices y unidades.
for name,rows,v in [('encabezado',[[1,1],[0,2]],2),('otro caso',[[3,0],[0,2]],6),('E1',[[3,1],[1,2]],5),('E2',[[2,-1],[1,1]],3),('E2 imagen',[[8,-3],[4,3]],36),('E3',[[1,2],[3,1]],-5),('E3 imagen',[[2,6],[6,3]],-30),('E4',[[2,4],[1,2]],0),('A',[[4,1],[2,3]],10),('B',[[k,1],[4,k]],k*k-4),('C',[[s.Rational(6,5),0],[0,s.Rational(3,2)]],s.Rational(9,5)),('Cii',[[s.Rational(6,5),s.Rational(3,10)],[0,s.Rational(3,2)]],s.Rational(9,5))]:det('H11',name,rows,v)
check('H11','C área',s.Rational(9,5)*150,270);check('H11','A área',s.Integer(10*4),40)
for n,z in [('raiz5',s.sqrt(5)),('menosraiz5',-s.sqrt(5)),('raiz3',s.sqrt(3)),('menosraiz3',-s.sqrt(3))]:check('H11','B '+n,s.Abs(z*z-4),1)
# Todas las matrices cuadradas explícitas: inventario de cobertura, sin inferir que su aparición sea una afirmación de valor.
import re
inventory=[]
def atom(v):
 v=v.strip().replace('\\,','').replace('{,}','.').replace('\\left','').replace('\\right','').replace('\\cdot','*')
 v=re.sub(r'\\(?:t?frac)\s*\{([^{}]+)\}\s*\{([^{}]+)\}',r'((\1)/(\2))',v)
 v=re.sub(r'\\(?:t?frac)\s*([0-9])\s*([0-9])',r'((\1)/(\2))',v)
 if re.search(r'[^\d\s+*/().-]',v):raise ValueError()
 return s.sympify(v,rational=True)
for p in sorted((root/'determinantes/lote28').glob('*.html')):
 H=p.name[:3]
 if H not in results:continue
 source=p.read_text();article=source[source.index('<article'):source.index('</article>')]
 for m in re.finditer(r'\\begin\{(vmatrix|pmatrix)\}(.+?)\\end\{\1\}',article,re.S):
  try:
   rows=[[atom(z) for z in r.split('&')] for r in m[2].split('\\\\')];M=s.Matrix(rows)
   if M.rows!=M.cols:continue
   got=leibniz(M);assert got==M.det()
   inventory.append({'hoja':H,'linea':source[:source.index('<article')+m.start()].count('\n')+1,'matriz':str(M),'determinante':str(got)})
  except (ValueError,TypeError,s.SympifyError):pass
payload={'base':__import__('subprocess').check_output(['git','rev-parse','HEAD'],cwd=root,text=True).strip(),'archivos':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (root/'determinantes/lote28').glob('*.html') if p.name[:3] in results},'casos':results,'inventario_matrices':inventory}
(out/'cuentas.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2))
print({H:len(v) for H,v in results.items()},'matrices explícitas',len(inventory),'todos los casos coinciden')
