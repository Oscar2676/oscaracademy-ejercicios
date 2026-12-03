"""62 JPG; Python3+SymPy. Solo escribe cuentas.json; dominios positivos de logaritmos."""
from pathlib import Path
import sympy as s,json
x,y,a,c=s.symbols('x y a c',positive=True);u,v,r=s.symbols('u v r',real=True)
t=s.Symbol('t',positive=True);n=s.Symbol('n',positive=True,integer=True);k=s.Symbol('k',nonnegative=True,integer=True)
P,p,T,C=s.symbols('P p T C',real=True)
loc=dict(x=x,y=y,a=a,c=c,u=u,v=v,r=r,P=P,p=p,T=T,C=C)
rows=[]
def ck(l,title,L,R,kind='identidad / cuenta exacta'):
 ok=L==R
 if not ok:
  try:ok=s.simplify(s.expand_log(L,force=False)-s.expand_log(R,force=False))==0
  except (TypeError,AttributeError):ok=False
 rows.append(dict(lamina=str(l),cuenta=title,tipo=kind,obtenido=str(L),esperado=str(R),coincide=bool(ok)))
def ids(l,pairs):
 for L,R in pairs:ck(l,L+' = '+R,s.sympify(L,locals=loc,rational=True),s.sympify(R,locals=loc,rational=True))
ids('4–15',[('2^3','8'),('log(8,2)','3'),('log(1,a)','0'),('log(a,a)','1'),('a^u*a^v','a^(u+v)'),('log(a^(u+v),a)','u+v'),('log(x*y,a)','log(x,a)+log(y,a)'),('a^u/a^v','a^(u-v)'),('log(a^(u-v),a)','u-v'),('log(x/y,a)','log(x,a)-log(y,a)'),('(a^u)^r','a^(u*r)'),('log(a^(u*r),a)','u*r'),('log(x^r,a)','r*log(x,a)'),('log(x,a)','log(x,c)/log(a,c)'),('exp(1)','E'),('log(E)','1')])
# Se exige a,c positivos distintos de1: log(a)/log(c) tiene denominadores no nulos.
for xx,yy in [(0,1),(1,2),(2,4),(3,8)]:
 ck('16–17',f'Exponencial punto({xx},{yy})',s.Integer(2)**xx,yy)
 ck('16–17',f'Reflejo({yy},{xx})',s.log(yy,2),xx)
for z in (s.Integer(-1),s.Integer(0),s.Integer(1)):
 ck('18 adicional',f'2^x crece desde x={z}',2**(z+1)>2**z,True,'desigualdad exacta')
 ck('18 adicional',f'(1/2)^x decrece desde x={z}',s.Rational(1,2)**(z+1)<s.Rational(1,2)**z,True,'control adicional, no prueba universal')
h=s.Symbol('h',real=True);z=s.Symbol('z',real=True)
ck('19 adicional','Dominio Bpositivo, ejemplo B1',s.solve_univariate_inequality(z-h>0,z),h<z,'dominio por signo')
ck('19 adicional','Dominio Bnegativo, ejemplo B-1',s.solve_univariate_inequality(-(z-h)>0,z),z<h,'dominio por signo')
ids('20–22',[('log(2-1,2)+2','log(1,2)+2'),('log(1,2)+2','2'),('sqrt(E)','E^(1/2)'),('sqrt(E)^2','E')])
ck(22,'Límite exacto de capitalización',s.limit((1+1/n)**n,n,s.oo),s.E,'límite, no redondeo')
ids(23,[('factorial(0)','1'),('factorial(3)','3*2*1'),('3*2*1','6')])
ck('24–25','Serie exacta de e',s.summation(1/s.factorial(k),(k,0,s.oo)),s.E,'serie convergente exacta')
ck(26,'Cuatro términos',sum(1/s.factorial(j) for j in range(4)),s.Rational(8,3))
ck('26 adicional','Aproximación parcial es inferior a e',bool(s.Rational(8,3)<s.E),True,'comparación exacta')
for j in range(4):ck('23–26 adicional',f'Término k={j}',1/s.factorial(j),[1,1,s.Rational(1,2),s.Rational(1,6)][j])
for j in range(1,4):ck('23 adicional',f'Recurrencia factorial k={j}',s.factorial(j),j*s.factorial(j-1))
ck(27,'Definición integral ln x',s.integrate(1/t,(t,1,x)),s.log(x),'integral exacta x>0')
ck(27,'Derivada de ln x',s.diff(s.log(x),x),1/x,'derivada exacta')
ck(28,'Partición integral orientada',s.integrate(1/t,(t,1,x))+s.integrate(1/t,(t,x,x*y)),s.log(x*y),'integral x,y>0')
ck('28–29','Sustitución t=xu, dt=xdu',x/(x*t),1/t)
ck(29,'Segunda integral transformada',s.integrate(x/(x*t),(t,1,y)),s.log(y),'integral exacta')
ck(29,'Regla producto por integrales',s.log(x*y),s.log(x)+s.log(y))
F=s.log(x*y)-s.log(x)
ck(30,'F prima',s.diff(F,x),y/(x*y)-1/x,'derivada')
ck(31,'F prima cero',y/(x*y)-1/x,0)
ck(31,'F constante, identidad universal positiva',F,F.subs(x,1))
ck(32,'F(1)',F.subs(x,1),s.log(1*y)-s.log(1))
ck(32,'F(1)=ln y',F.subs(x,1),s.log(y))
ids('34–40',[('3^4','81'),('log(81,3)','4'),('log(24,2)-log(3,2)','log(24/3,2)'),('log(24/3,2)','log(8,2)'),('log(8,2)','3'),('1000*(1+0.10)^2','1000*1.10^2'),('1000*1.10^2','1000*1.21'),('1000*1.21','1210')])
for j,expected in enumerate((1000,1100,1210)):
 ck('38–40 adicional',f'Capital al año{j}',s.Integer(1000)*s.Rational(11,10)**j,expected,'etapas del modelo')
ids('42–54',[('25/100','1/4'),('1/4','0.25'),('(a/100)*(c/100*C)','a*c/10000*C'),('0.20*0.30*500','0.06*500'),('0.06*500','30'),('30/2','15'),('7200/4','1800'),('T-p*T/100','(1-p/100)*T'),('T+p*T/100','(1+p/100)*T'),('0.80*1.19*T','0.952*T'),('(18/100)*250','4500/100'),('4500/100','45')])
TT=s.Symbol('TT',nonzero=True,real=True);pp=s.Symbol('pp',nonzero=True,real=True)
ck('44','Despeje p, total no nulo',s.solve(P-p*TT/100,p),[100*P/TT],'solución simbólica')
ck('45','Despeje T, tasa no nula',s.solve(P-pp*T/100,T),[100*P/pp],'solución simbólica')
ids('56–60',[('36*100/12','300'),('0.12*300','36'),('5700/3','1900'),('9000/5','1800')])
for L,R in [(36,s.Rational(12,100)*T),(T,s.Integer(36)*100/12),(T,300)]:
 ck('56–57','Conjunto solución recuperar total',s.solveset(L-R,T,domain=s.Interval.open(0,s.oo)),s.FiniteSet(300),'conjunto solución exacto')
ck(60,'Menor precio por kg',1800<1900,True,'comparación')
ck('49 adicional','Cambio desde100hasta95.2',100*(s.Rational(952,10)-100)/100,s.Rational(-48,10),'cambio porcentual en por ciento')
assert all(z['coincide'] for z in rows),[z for z in rows if not z['coincide']]
Path(__file__).with_name('cuentas.json').write_text(json.dumps(dict(pieza='E-0014-21',laminas_leidas=62,comprobaciones=len(rows),coinciden=len(rows),discrepancias=0,detalle=rows,nota='Logaritmos reales con argumentos positivos,bases positivas distintas de1;series y límites exactos. Ejemplos de monotonía no son prueba universal. No certifica animaciones ni edición.'),ensure_ascii=False,indent=2)+'\n')
print(len(rows),'comprobaciones coinciden')
