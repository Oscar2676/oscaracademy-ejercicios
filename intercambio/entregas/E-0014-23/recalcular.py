"""P-0014 pieza23. Python3+SymPy. Solo escribe cuentas.json junto al script."""
import json
from pathlib import Path
import sympy as s
R=[]
def eq(l,n,a,b):
 a,b=s.sympify(a),s.sympify(b);d=s.simplify(a-b)
 R.append(dict(lamina=l,cuenta=n,izquierda=str(a),derecha=str(b),residuo=str(d),coincide=bool(d==0)))
def chain(l,n,*xs):
 for j,(a,b) in enumerate(zip(xs,xs[1:]),1):eq(l,f'{n} paso{j}',a,b)
a,b,c,d,e,f,g,h,i,k,x,y,p,q=s.symbols('a b c d e f g h i k x y p q')
A=s.Matrix([[2,3],[1,4]])
eq('4','a12',A[0,1],3)
chain('5–6','detA',A.det(),2*4-3*1,8-3,5)
u=s.Matrix([2,1]);v=s.Matrix([3,4])
for j,z in enumerate([5,5]):eq('7–8',f'(u+v){j}',(u+v)[j],z)
eq('7–8','área',abs(s.Matrix.hstack(u,v).det()),5)
eq('7–8','orientación invertida, control adicional',s.Matrix.hstack(v,u).det(),-5)
G=s.Matrix([[a,b,c],[d,e,f],[g,h,i]])
chain('9','tercer orden',G.det(),a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g),a*e*i+b*f*g+c*d*h-c*e*g-b*d*i-a*f*h)
chain('10–12','ejemplo tercero',s.Matrix([[1,2,0],[0,1,0],[3,2,4]]).det(),1*(1*4-0*2)-2*(0*4-0*3)+0*(0*2-1*3),1*(4-0)-2*(0-0)+0*(0-3),1*4-2*0+0*(-3),4-0+0,4)
M=s.Matrix([[a,b],[c,d]])
chain('13–14','traspuesta',M.T.det(),a*d-c*b,a*d-b*c,M.det())
chain('15–16','intercambio',s.Matrix([[c,d],[a,b]]).det(),c*b-d*a,-M.det())
chain('17','escala de una fila',s.Matrix([[k*a,k*b],[c,d]]).det(),k*a*d-k*b*c,k*M.det())
chain('18–20','sumar k fila2 a fila1',s.Matrix([[a+k*c,b+k*d],[c,d]]).det(),(a+k*c)*d-(b+k*d)*c,a*d+k*c*d-b*c-k*d*c,a*d-b*c,M.det())
B=s.Matrix(2,2,s.symbols('j:4'))
eq('21','producto simbólico orden2',(M*B).det(),M.det()*B.det())
eq('21','inversa, dominio detM≠0',M.inv().det(),1/M.det())
eq('21','identidad',s.eye(2).det(),1)
chain('22–23','eliminar y, lado izquierdo',d*(a*x+b*y)-b*(c*x+d*y),d*a*x+d*b*y-b*c*x-b*d*y,(a*d-b*c)*x)
xx=(d*p-b*q)/(a*d-b*c);yy=(a*q-c*p)/(a*d-b*c)
eq('22–23','Cramer primera ecuación',a*xx+b*yy,p)
eq('22–23','Cramer segunda ecuación',c*xx+d*yy,q)
S=s.Matrix([[1,1,0],[0,1,1],[1,0,1]]);rhs=s.Matrix([3,5,4]);sol=s.Matrix([1,2,3])
chains=[('25–27',S,[1*(1*1-1*0)-1*(0*1-1*1),1*(1-0)-1*(0-1),1*1-1*(-1),1+1,2]),
('28–30',s.Matrix([[3,1,0],[5,1,1],[4,0,1]]),[3*(1*1-1*0)-1*(5*1-1*4),3*(1-0)-1*(5-4),3*1-1*1,3-1,2]),
('31–33',s.Matrix([[1,3,0],[0,5,1],[1,4,1]]),[1*(5*1-1*4)-3*(0*1-1*1),1*(5-4)-3*(0-1),1*1-3*(-1),1+3,4]),
('34–36',s.Matrix([[1,1,3],[0,1,5],[1,0,4]]),[1*(1*4-5*0)-1*(0*4-5*1)+3*(0*0-1*1),1*(4-0)-1*(0-5)+3*(0-1),1*4-1*(-5)+3*(-1),4+5-3,6])]
for l,T,vals in chains:chain(l,'expansión',T.det(),*vals)
for j in range(3):
 T=S.copy();T[:,j]=rhs
 eq('24–36',f'columna sustituida {j+1}',T.det(),[2,4,6][j])
 eq('37–42',f'incógnita {j+1}',T.det()/S.det(),sol[j])
 eq('43',f'ecuación {j+1}',(S*sol)[j],rhs[j])
chain('44–46','ejercicio A',s.Matrix([[3,2],[4,5]]).det(),3*5-2*4,15-8,7)
I=s.eye(2);B=2*I;AB=A*B
for j in range(2):
 for z in range(2):
  eq('47',f'2I[{j},{z}]',B[j,z],[[2,0],[0,2]][j][z])
  eq('51',f'AB[{j},{z}]',AB[j,z],[[4,6],[2,8]][j][z])
chain('49','detA',A.det(),2*4-3*1,5)
chain('50','detB',B.det(),2*2,4)
chain('51–52','detAB',AB.det(),4*8-6*2,20)
chain('53','producto determinantes',A.det()*B.det(),5*4,20)
C=s.Matrix([[2,1],[1,2]]);crhs=s.Matrix([18000,15000]);csol=s.Matrix([7000,4000])
chain('55–56','D entradas',C.det(),2*2-1*1,4-1,3)
CX=C.copy();CX[:,0]=crhs;CY=C.copy();CY[:,1]=crhs
chain('57–59','Dx entradas',CX.det(),18000*2-1*15000,36000-15000,21000)
eq('59','x entradas',s.Rational(21000,3),7000)
chain('60–62','Dy entradas',CY.det(),2*15000-18000*1,30000-18000,12000)
eq('62','y entradas',s.Rational(12000,3),4000)
for j in range(2):eq('63',f'compra {j+1}',(C*csol)[j],crhs[j])
eq('63','dos adultos y un infantil',2*7000+4000,18000)
eq('63','un adulto y dos infantiles',7000+2*4000,15000)
res=dict(pieza='E-0014-23',comprobaciones=len(R),coinciden=sum(t['coincide'] for t in R),discrepancias=sum(not t['coincide'] for t in R),cuentas=R)
Path(__file__).with_name('cuentas.json').write_text(json.dumps(res,ensure_ascii=False,indent=2)+'\n')
print(f"{len(R)} comprobaciones, {res['discrepancias']} discrepancias")
assert not res['discrepancias']
