"""Cuentas independientes sobre las 33 imágenes; Python 3 + SymPy.
El muestreo de gráficas no acredita todos los píxeles ni animaciones.
"""
import sympy as s
import json
from pathlib import Path
R=s.Rational
x,t,z=s.symbols('x t tau', real=True)
A,k,T0,Ta,C,C1,C2,a,b,c,r=s.symbols('A k T0 Ta C C1 C2 a b c r',real=True)
p=s.symbols('s',positive=True)
rows=[]
def ck(l,desc,lhs,rhs):
 lhs,rhs=s.sympify(lhs),s.sympify(rhs)
 rows.append(dict(lamina=l,cuenta=desc,obtenido=str(lhs),esperado=str(rhs),coincide=s.simplify(s.expand_complex(lhs-rhs))==0))
y=3*s.exp(2*x)
ck('3','u prima',s.diff(2*x,x),2)
ck('3','derivada propuesta',s.diff(y,x),6*s.exp(2*x))
ck('3','miembro derecho',2*y,6*s.exp(2*x))
ck('3','valor inicial',y.subs(x,0),3)
y=A*s.exp(k*t)
ck('5','familia exponencial satisface ecuación',s.diff(y,t)-k*y,0)
ck('5','constante inicial',y.subs(t,0),A)
ck('5,7','solución nula',s.diff(s.Integer(0),t),0)
ck('7','despeje y=Aexp(2x)',s.diff(A*s.exp(2*x),x)-2*A*s.exp(2*x),0)
ck('7','derivada ln|y| para y>0',s.diff(s.log(x),x),1/x)
ck('7','derivada ln|y| para y<0',s.diff(s.log(-x),x),1/x)
y=Ta+(T0-Ta)*s.exp(-k*t)
ck('9','cambio u=T-Ta',s.diff(y-Ta,t),s.diff(y,t))
ck('9','enfriamiento residual',s.diff(y,t)+k*(y-Ta),0)
ck('9','temperatura inicial',y.subs(t,0),T0)
ck('9','equilibrio T=Ta',s.diff(Ta,t)+k*(Ta-Ta),0)
yn=s.Integer(1)
for n in range(6):
 ck('10–11',f'x{n}',R(n,2),n*R(1,2))
 ck('10–11',f'y{n}',yn,R(3,2)**n)
 yn+=R(1,2)*yn
ck('11','primer paso',1+R(1,2),R(3,2))
ck('11','segundo paso',R(3,2)+R(1,2)*R(3,2),R(9,4))
ck('11','exacta redondeada a milésimas',s.floor(s.E*1000+R(1,2))/1000,R(2718,1000))
ck('11','error absoluto redondeado',s.floor((s.E-R(9,4))*1000+R(1,2))/1000,R(468,1000))
# ln|x|: trabajar por separado en semiejes.
for log,dom in [(s.log(x),'x>0'),(s.log(-x),'x<0')]:
 v=log+C;y=x*v
 ck('13',f'v prima {dom}',s.diff(v,x),1/x)
 ck('13',f'residual homogénea {dom}',s.diff(y,x)-(1+y/x),0)
 ck('13',f'producto {dom}',s.diff(y,x),v+x*s.diff(v,x))
y=2*s.exp(x*s.log(3))
ck('15','k=ln3',s.exp(s.log(3)),3)
ck('15','valor en 0',y.subs(x,0),2)
ck('15','valor en 1',y.subs(x,1),6)
ck('15','ecuación con k determinado',s.diff(y,x)-s.log(3)*y,0)
y=3*t+2
ck('17','primera derivada',s.diff(y,t),3)
ck('17','segunda derivada',s.diff(y,t,2),0)
ck('17','dato y0',y.subs(t,0),2)
ck('17','dato yprima0',s.diff(y,t).subs(t,0),3)
y=s.exp(r*t)
ck('19','primera derivada',s.diff(y,t),r*y)
ck('19','segunda derivada',s.diff(y,t,2),r*r*y)
ck('19','factor característico',a*s.diff(y,t,2)+b*s.diff(y,t)+c*y,y*(a*r*r+b*r+c))
ck('20','raíz doble',r*r-2*r+1,(r-1)**2)
y=t*s.exp(t)
ck('20','derivada texp(t)',s.diff(y,t),(1+t)*s.exp(t))
ck('20','segunda derivada texp(t)',s.diff(y,t,2),(2+t)*s.exp(t))
for yy in [s.exp(t),y]:
 ck('20','residual raíz doble '+str(yy),s.diff(yy,t,2)-2*s.diff(yy,t)+yy,0)
ck('20','Wronskiano',s.exp(t)*s.diff(y,t)-s.exp(t)*y,s.exp(2*t))
for rr in [s.I,-s.I]:ck('20','raíz compleja '+str(rr),rr*rr+1,0)
ck('20','Euler compleja',s.exp(s.I*t),s.cos(t)+s.I*s.sin(t))
for yy in [s.cos(t),s.sin(t)]:ck('20','residual trig '+str(yy),s.diff(yy,t,2)+yy,0)
y=C1*s.cos(t)+C2*s.sin(t)+2
ck('22','particular constante',s.diff(s.Integer(2),t,2)+2,2)
ck('22','general no homogénea',s.diff(y,t,2)+y,2)
# Dominio Laplace real s>0; transformadas por integración exacta.
ck('24','integral hasta R',s.integrate(s.exp(-p*t),(t,0,r)),(1-s.exp(-p*r))/p)
ck('24','transformada de 1',s.integrate(s.exp(-p*t),(t,0,s.oo)),1/p)
F,f0,f1=s.symbols('F f0 f1',real=True)
ck('26','segunda derivada formal',p*(p*F-f0)-f1,p*p*F-p*f0-f1)
Y=3/(p+2)
ck('28','despeje Y',p*Y-3+2*Y,0)
y=3*s.exp(-2*t)
ck('28','transformada directa',s.integrate(s.exp(-p*t)*y,(t,0,s.oo)),Y)
ck('28','derivada',s.diff(y,t),-6*s.exp(-2*t))
ck('28','residual',s.diff(y,t)+2*y,0)
ck('28','dato inicial',y.subs(t,0),3)
ck('30','producto de funciones',s.exp(-z)*s.exp(-(t-z)),s.exp(-t))
ck('30','convolución exacta',s.integrate(s.exp(-z)*s.exp(-(t-z)),(z,0,t)),t*s.exp(-t))
y=t*s.exp(-t)
ck('31','despeje Y', (p+1)/(p+1)**2,1/(p+1))
ck('31','transformada de convolución',s.integrate(s.exp(-p*t)*y,(t,0,s.oo)),1/(p+1)**2)
ck('31','derivada',s.diff(y,t),s.exp(-t)-t*s.exp(-t))
ck('31','residual forzado',s.diff(y,t)+y,s.exp(-t))
ck('31','dato inicial',y.subs(t,0),0)
ck('29','máximo en t=1',s.diff(y,t).subs(t,1),0)
ck('29','altura máxima aproximada',s.floor(s.exp(-1)*1000+R(1,2))/1000,R(368,1000))
out={'total':len(rows),'coinciden':sum(v['coincide'] for v in rows),'discrepancias':[v for v in rows if not v['coincide']],'cuentas':rows,'limites':'Prueba de identidades y ejemplos, no prueba de todos los teoremas, propiedades visuales o edición. Gráficas sin ecuación no permiten cotejo exacto de cada curva.'}
Path(__file__).with_name('cuentas.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(out['total'],out['coinciden'],out['discrepancias'])
