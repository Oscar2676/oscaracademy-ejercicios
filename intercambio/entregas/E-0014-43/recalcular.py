from pathlib import Path
import json
from fractions import Fraction as F
import sympy as s
import mpmath as m
m.mp.dps=45
x,a,b=s.symbols('x a b',positive=True);r=s.symbols('r',real=True)
cs=[];bad=[]
def ck(id,l,label,u,v):
 ok=bool(u==v) if isinstance(u,(bool,list,tuple,float)) else bool(s.simplify(u-v)==0)
 cs.append(dict(id=id,lamina=l,cuenta=label,obtenido=str(u),esperado=str(v),coincide=ok))
def near(id,l,label,u,v):
 err=abs(u-v);cs.append(dict(id=id,lamina=l,cuenta=label,obtenido=m.nstr(u,35),esperado=m.nstr(v,35),error=m.nstr(err,5),tolerancia='1e-35',coincide=bool(err<m.mpf('1e-35'))))
def logbounds(q,N=160):
 # Integrating a finite geometric expansion gives the displayed series+bound.
 u=F(q-1,q+1);lo=2*sum((u**(2*k+1)/F(2*k+1) for k in range(N)),F(0))
 tail=2*u**(2*N+1)/(F(2*N+1)*(1-u*u));return lo,lo+tail
for q,dec,l,id in [(2,'0.693','6,11,15,18,20','D1-ln2'),(3,'1.099','10,11,15,20','D1-ln3'),(6,'1.792','3,11,15,20','D1-ln6'),(8,'2.079','18,20','D1-ln8')]:
 lo,hi=logbounds(q);assert F(dec)<lo or F(dec)>hi
 ck(id,l,'igualdad exacta ln'+str(q)+'='+dec,s.log(q),s.Rational(dec));bad.append(id)
 cs[-1]['certificado']='El decimal queda fuera de cotas racionales por serie geométrica integrada.'
 cs[-1]['cota_inferior']=m.nstr(m.mpf(lo.numerator)/lo.denominator,35);cs[-1]['cota_superior']=m.nstr(m.mpf(hi.numerator)/hi.denominator,35)
 ck('round-'+str(q),l,'redondeo a3 decimales',round(float(m.log(q)),3),float(dec))
ck('D1-lnmedio','20','igualdad exacta ln(1/2)=-0.693',s.log(s.Rational(1,2)),-s.Rational(693,1000));bad.append('D1-lnmedio')
ck('round-medio','20','redondeo negativo',round(float(m.log(m.mpf('.5'))),3),-.693)
ck('ln1','3,7,12,16','logaritmo en1',s.log(1),0)
ck('deriv-ln','4','derivada',s.diff(s.log(x),x),1/x)
ck('deriv-producto','7','cadena a fijo',s.diff(s.log(a*x),x),1/x)
ck('deriv-cociente','14','cadena b fijo',s.diff(s.log(x/b),x),1/x)
ck('deriv-potencia','16','cadena potencia positiva',s.diff(s.log(x**r),x),r/x)
ck('comparacion-potencia','16','derivada r ln x',s.diff(r*s.log(x),x),r/x)
ck('producto-base','7','constante evaluando en1',s.log(a*1)-s.log(1),s.log(a))
ck('cociente-base','14','constante evaluando en b',s.log(b/b)-s.log(b),-s.log(b))
ck('potencia-base','16','constante evaluando en1',s.log(1**r)-r*s.log(1),0)
ck('sub-prod','9','Jacobiano',a/(a*x),1/x)
ck('sub-pow','17','Jacobiano',r*x**(r-1)/(x**r),r/x)
ck('ln1000','19','logaritmo base10',s.log(1000,10),3)
ck('base10','19','logaritmo de base',s.log(10,10),1)
ck('sum-dec','11,20','suma decimales visibles',s.Rational(693,1000)+s.Rational(1099,1000),s.Rational(1792,1000))
ck('resta-dec','15,20','resta decimales visibles',s.Rational(1792,1000)-s.Rational(1099,1000),s.Rational(693,1000))
ck('triple-dec','18,20','triple de decimal visible',3*s.Rational(693,1000),s.Rational(2079,1000))
tops=[s.Rational(1),s.Rational(667,1000),s.Rational(1,2),s.Rational(2,5)]
bot=[s.Rational(1,2),s.Rational(333,1000),s.Rational(1,4),s.Rational(1,5)]
areas=[s.Rational(1,2),s.Rational(333,1000),s.Rational(1,4),s.Rational(1,5)]
for j,(hi,low,area) in enumerate(zip(tops,bot,areas),1):
 id='table-top-'+str(j);ck(id,'10','ancho .5 por altura visible fila'+str(j),hi/2,area)
 if j==2:bad.append(id)
 ck('table-bottom-'+str(j),'10','ancho1 por altura visible fila'+str(j),low,area)
exact=s.Rational(1,2)+s.Rational(1,3)+s.Rational(1,4)+s.Rational(1,5)
ck('sum-visible','10','suma areas mostradas',sum(areas),s.Rational(1283,1000))
ck('D1-upper','10','suma superior exacta=1.283',exact,s.Rational(1283,1000));bad.append('D1-upper')
ck('sum-upper','10','suma superior racional',exact,s.Rational(77,60))
ck('excess-upper','10','suma superior mayor integral',bool(m.mpf(77)/60>m.log(3)),True)
for j,left in enumerate([m.mpf(1),m.mpf('1.5'),m.mpf(2),m.mpf('2.5')],1):
 near('area-scale-'+str(j),'10','duplicar ancho/dividir alto',m.mpf('.5')/left,1/(2*left))
 near('area-integral-'+str(j),'10','intervalos transformados',m.quad(lambda t:1/t,[left,left+m.mpf('.5')]),m.quad(lambda t:1/t,[2*left,2*left+1]))
for av,bv in [(2,3),(.5,3),(2,.5),(.5,.25),(1,1)]:
 av=m.mpf(av);bv=m.mpf(bv);lab=m.nstr(av,4)+'_'+m.nstr(bv,4)
 near('producto-'+lab,'7-11','producto integral',m.quad(lambda t:1/t,[1,av*bv]),m.quad(lambda t:1/t,[1,av])+m.quad(lambda t:1/t,[1,bv]))
 near('cociente-'+lab,'12-15','cociente integral',m.quad(lambda t:1/t,[1,av/bv]),m.quad(lambda t:1/t,[1,av])-m.quad(lambda t:1/t,[1,bv]))
for av in [m.mpf(2),m.mpf('.5')]:
 for rv in [m.mpf(-2),m.mpf('-.5'),m.mpf(0),m.mpf('.5'),m.sqrt(2),m.mpf(3)]:
  label=m.nstr(av,4)+'_'+m.nstr(rv,5)
  near('potencia-'+label,'16-18','potencia integral, incluido r negativo/0/irracional',m.quad(lambda t:1/t,[1,av**rv]),rv*m.quad(lambda t:1/t,[1,av]))
near('pendientes','6','pendientes en4',1/m.mpf(4),m.mpf('.25'))
near('gap','6','separacion ln8-ln4',m.log(8)-m.log(4),m.log(2))
near('2a6','8-11,15','area2a6',m.quad(lambda t:1/t,[2,6]),m.log(3))
near('1a2','11,15,18','area1a2',m.quad(lambda t:1/t,[1,2]),m.log(2))
near('2a4','18','area2a4',m.quad(lambda t:1/t,[2,4]),m.log(2))
near('4a8','18','area4a8',m.quad(lambda t:1/t,[4,8]),m.log(2))
for base in [m.mpf(10),m.mpf('.5')]:
 for av in [m.mpf(2),m.mpf('.25')]:
  y=m.log(av)/m.log(base)
  near('cambio-'+m.nstr(base)+'_'+m.nstr(av),'19','vuelta de cambio de base',base**y,av)
fails=[c['id'] for c in cs if not c['coincide']];assert sorted(fails)==sorted(bad),(fails,bad)
out=dict(total=len(cs),coinciden=sum(c['coincide'] for c in cs),discrepancias=len(fails),discrepancias_esperadas=bad,comprobaciones=cs)
Path(__file__).with_name('cuentas.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print({k:out[k] for k in ['total','coinciden','discrepancias']})
