"""90 JPG; Python3+SymPy. Solo escribe cuentas.json. Raíces impares reales explícitas."""
from pathlib import Path
import sympy as s,json
x=s.Symbol('x',real=True);a,b,c,d=s.symbols('a b c d',real=True,nonzero=True)
m,n=s.symbols('m n',integer=True);u,v,N=s.symbols('u v N',integer=True,nonnegative=True)
t=s.Symbol('t',real=True,nonzero=True);j=s.Symbol('j',integer=True,positive=True)
loc=dict(x=x,a=a,b=b,c=c,d=d,m=m,n=n,t=t,u=u,v=v,N=N)
rows=[]
def ck(l,title,L,R,kind='identidad exacta'):
 ok=L==R
 if not ok:
  try:ok=s.simplify(L-R)==0
  except (TypeError,AttributeError):ok=False
 rows.append(dict(lamina=str(l),cuenta=title,tipo=kind,obtenido=str(L),esperado=str(R),coincide=bool(ok)))
def ids(l,pairs):
 for L,R in pairs:ck(l,L+' = '+R,s.sympify(L,locals=loc,rational=True),s.sympify(R,locals=loc,rational=True))
def eq(l,pairs,target):
 for L,R in pairs:ck(l,L+' = '+R,s.solveset(s.sympify(L,locals=loc,rational=True)-s.sympify(R,locals=loc,rational=True),x,domain=s.S.Reals),s.FiniteSet(target),'conjunto solución')
ids('4–7',[('0.37','37/100'),('3/8','(3*125)/(8*125)'),('3/8','375/1000'),('3/8','0.375'),('10^N','2^N*5^N'),('2^u*5^v*2^(N-u)*5^(N-v)','10^N')])
ck('8–10','0,27 periódico por serie exacta',s.summation(27/s.Integer(100)**j,(j,1,s.oo)),s.Rational(3,11),'serie geométrica')
eq('8–10',[('x','3/11'),('100*x','27+3/11'),('100*x-x','27'),('99*x','27'),('x','27/99'),('x','3/11')],s.Rational(3,11))
ck('11–14','0,1(6) por serie',s.Rational(1,10)+s.summation(6/s.Integer(10)**(j+1),(j,1,s.oo)),s.Rational(1,6),'serie exacta')
eq('11–14',[('x','1/6'),('10*x','1+2/3'),('100*x','16+2/3'),('100*x-10*x','15'),('90*x','15'),('x','15/90'),('x','1/6')],s.Rational(1,6))
ck(15,'1/7 periódico142857',s.summation(142857/s.Integer(10)**(6*j),(j,1,s.oo)),s.Rational(1,7),'serie exacta')
ck(15,'Primeras seis cifras de sqrt2',s.floor(s.sqrt(2)*10**6),1414213)
ids(17,[('0.625','625/1000'),('625/1000','5/8')])
eq('19–20',[('x','4/9'),('10*x','4+4/9'),('10*x-x','4'),('9*x','4'),('x','4/9')],s.Rational(4,9))
ids(22,[('1.25','125/100'),('(125/100)*100','125')])
# a/b=c/d parametrizada por a=tb,c=td; exclusiones adicionales t!=1 al dividir composición/descomposición.
ids('24–28',[('(a/b-c/d)*b*d','a*d-b*c'),('b/(t*b)','d/(t*d)'),('(t*b)/(t*d)','b/d'),('(t*b)/b+1','(t*d)/d+1'),('(t*b+b)/b','(t*d+d)/d'),('(t*b-b)/b','(t*d-d)/d'),('(t*b+b)/(t*b-b)','(t*d+d)/(t*d-d)'),('6/3','10/5'),('(6+3)/(6-3)','3'),('(10+5)/(10-5)','3')])
eq('29–31',[('x/12','5/8'),('x','12*5/8'),('x','60/8'),('x','15/2')],s.Rational(15,2))
ids('33–36',[('(a+b)/b','a/b+b/b'),('(3/4)+1','3/4+4/4'),('3/4+1','7/4'),('5400/3','1800'),('5*1800','9000')])
ids('38–54',[('3^4','3*3*3*3'),('3^4','9*3*3'),('3^4','27*3'),('3^4','81'),('a^m*a^n','a^(m+n)'),('a^m/a^n','a^(m-n)'),('2^3*2^2','2^5'),('2^3*2^2','32'),('2^5/2^2','2^3'),('2^5/2^2','8'),('a^n/a^n','1'),('a^n/a^n','a^(n-n)'),('a^n/a^n','a^0'),('a^0','1'),('a^0/a^n','a^(-n)'),('a^(-n)','1/a^n'),('2^(-3)','1/2^3'),('2^(-3)','1/8'),('(a^m)^n','a^(m*n)'),('(a*b)^n','a^n*b^n'),('(a/b)^n','a^n/b^n'),('(-2)^4','16'),('(-2)^3','-8'),('(-1)^(2*m)','1'),('(-1)^(2*m+1)','-1'),('-2^2','-4'),('(2^3)^2','2^6'),('(2^3)^2','64'),('2^(3^2)','2^9'),('2^(3^2)','512'),('2^5+2^3','2^3*2^2+2^3'),('2^5+2^3','2^3*(2^2+1)'),('2^3*(2^2+1)','8*(4+1)'),('2^3*(2^2+1)','40')])
ids('57–66',[('sqrt((-1)^2)','sqrt(1)'),('sqrt((-1)^2)','1'),('(-1)^(2*(1/2))','(-1)^1'),('(-1)^(2*(1/2))','-1'),('5^3/5^2','(5*5*5)/(5*5)'),('5^3/5^2','5'),('3^(-2)/3^(-4)','3^(-2-(-4))'),('3^(-2-(-4))','3^2'),('3^2','9'),('6*2^3','6*8'),('6*8','48')])
for k in range(4):ck('64–66 adicional',f'Duplicación etapa{k}',6*2**k,[6,12,24,48][k],'primeros términos del modelo')
ids('68–70',[('sqrt(25)','5'),('5^2','25'),('(-2)^3','-8'),('sqrt(x^2)','Abs(x)'),('sqrt((-3)^2)','sqrt(9)'),('sqrt((-3)^2)','3')])
ck(68,'Raíz cúbica real de -8',s.real_root(-8,3),-2)
A=s.Symbol('A',nonnegative=True);B=s.Symbol('B',positive=True)
for title,L,R in [('producto cuadrado',(s.sqrt(A)*s.sqrt(B))**2,A*B),('raíz producto',s.sqrt(A*B),s.sqrt(A)*s.sqrt(B)),('cociente cuadrado',(s.sqrt(A)/s.sqrt(B))**2,A/B),('raíz cociente',s.sqrt(A/B),s.sqrt(A)/s.sqrt(B))]:ck('71–72',title,L,R)
ids('73–82',[('sqrt(72)','sqrt(36*2)'),('sqrt(36*2)','6*sqrt(2)'),('sqrt(18)+sqrt(8)','3*sqrt(2)+2*sqrt(2)'),('sqrt(18)+sqrt(8)','5*sqrt(2)'),('64^(1/6)','2'),('1/sqrt(3)*sqrt(3)/sqrt(3)','sqrt(3)/3'),('1/(sqrt(5)+2)*(sqrt(5)-2)/(sqrt(5)-2)','(sqrt(5)-2)/(sqrt(5)^2-2^2)'),('(sqrt(5)-2)/(5-4)','sqrt(5)-2'),('sqrt(98)','sqrt(49*2)'),('sqrt(49*2)','7*sqrt(2)')])
ck('75', 'Raíz cúbica de raíz cuadrada para A≥0',s.real_root(s.sqrt(A),3),A**s.Rational(1,6))
ck('75–76','Raíz interior64',s.sqrt(64),8);ck('76','Raíz exterior8',s.real_root(8,3),2)
ck(78,'Racionalizar cúbica',s.real_root(4,3)/s.real_root(8,3),s.real_root(4,3)/2)
ck('78 adicional','Producto que completa cubo',s.real_root(2,3)*s.real_root(4,3),2)
ck('84','Raíz quinta real de -32',s.real_root(-32,5),-2)
ck('84–85','Potencia racional real3/5',s.real_root(-32,5)**3,-8)
ck('87–88','Lado positivo de patio',s.solveset(x*x-81,x,domain=s.Interval.open(0,s.oo)),s.FiniteSet(9),'conjunto solución con longitud positiva')
ids('87–88',[('sqrt(81)','9'),('9^2','81')])
assert all(z['coincide'] for z in rows),[z for z in rows if not z['coincide']]
Path(__file__).with_name('cuentas.json').write_text(json.dumps(dict(pieza='E-0014-20',laminas_leidas=90,comprobaciones=len(rows),coinciden=len(rows),discrepancias=0,detalle=rows,nota='Símbolos con dominios; potencias enteras y raíces impares REALES. Composición/descomposición exige t≠1. Demostraciones generales también revisadas a mano; cifras y ejemplos no sustituyen pruebas. No certifica reproducción.'),ensure_ascii=False,indent=2)+'\n')
print(len(rows),'comprobaciones coinciden')
