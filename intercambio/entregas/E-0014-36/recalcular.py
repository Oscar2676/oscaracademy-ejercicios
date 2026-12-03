"""Estadística prototipo REV04. Python 3, SymPy, Pillow. Compara JPG autorizados."""
import sympy as s
import json,statistics as st
from pathlib import Path
from PIL import Image
rows=[]
def ck(l,desc,v,w,tipo='cuenta'):
 v,w=s.sympify(v),s.sympify(w)
 rows.append(dict(lamina=l,cuenta=desc,obtenido=str(v),esperado=str(w),coincide=bool(v==w or s.simplify(v-w)==0),tipo=tipo))
for l,vs in [('1',[2,4,6]),('2',[3,4,5]),('3',[4,4,4])]:
 ck(l,'conservación del total',sum(vs),12);ck(l,'media',s.Rational(sum(vs),len(vs)),4)
ck('5','número de términos 1…5',5-1+1,5)
ck('6','primer término',2,2);ck('7','dos términos',2+4,6);ck('8','tres términos',2+4+6,12)
data=[8,2,9,3,5]
ck('9–11','n',len(data),5);ck('9–11','posición impar',s.Rational(len(data)+1,2),3);ck('9–11','mediana',st.median(data),5)
ck('11','datos menores',sum(x<5 for x in data),2);ck('11','datos mayores',sum(x>5 for x in data),2)
for l,ds,v in [('12 grupo1',[3,4,5],s.Rational(2,3)),('12 grupo2',[1,4,7],6),('19–20 grupo2',[2,4,6],s.Rational(8,3))]:
 mean=s.Rational(sum(ds),len(ds));var=sum((s.Integer(x)-mean)**2 for x in ds)/len(ds)
 ck(l,'media',mean,4);ck(l,'varianza poblacional',var,v);ck(l,'desviación',s.sqrt(var),s.sqrt(v))
for x,d,q in [(2,-2,4),(4,0,0),(6,2,4)]:ck('13–15','desviación '+str(x),x-4,d);ck('15','cuadrado '+str(x),(x-4)**2,q)
ck('15','suma cuadrados',4+0+4,8);ck('15','varianza',s.Rational(8,3),s.Rational(8,3))
hist=[1,2,2,3,4,4,5,7];bins=[(1,3),(3,5),(5,7),(7,9)]
for (a,b),n in zip(bins,[3,3,1,1]):
 ck('16–18','frecuencia '+str((a,b)),sum(a<=x<b for x in hist),n)
 ck('18','ancho '+str((a,b)),b-a,2)
ck('18','total frecuencias',3+3+1+1,8)
for val,w in [(s.sqrt(s.Rational(2,3)),s.Rational(82,100)),(s.sqrt(s.Rational(8,3)),s.Rational(163,100))]:ck('19–20','redondeo sigma',s.Rational(str(round(float(val),2))),w)
x=s.symbols('x',real=True)
for l,mu,sigma in [('21',0,s.Integer(1)),('22',2,s.Integer(1)),('23',2,s.Rational(17,10))]:
 f=s.exp(-(x-mu)**2/(2*sigma*sigma))/(sigma*s.sqrt(2*s.pi))
 ck(l,'integral densidad sobre R',s.integrate(f,(x,-s.oo,s.oo)),1)
 ck(l,'derivada en centro',s.diff(f,x).subs(x,mu),0)
 ck(l,'altura en centro',f.subs(x,mu),1/(sigma*s.sqrt(2*s.pi)))
source=Path(__file__).resolve().parents[2]/'fuentes/laminas/estadistica-prototipo-rev04'
for n in [21,22,23]:
 im=Image.open(source/f'l-{n:02}.jpg').convert('RGB');cols=[]
 for xx in range(30,541):
  count=0
  for yy in range(138,386):
   R,G,B=im.getpixel((xx,yy))
   count+=int(R>140 and G>110 and R>1.3*B and G>1.2*B)
  cols.append((count,xx))
 count,marker=max(cols)
 # Marca5 leída en el JPG junto a x≈230. No se infiere una media numérica
 # desde píxeles: solo orden izquierda/derecha, robusto a varios píxeles.
 assert count>=15
 ck(str(n),'marcador central a derecha de marca5,pero mu0/2<5',int(marker>230),0,'representación')
 rows[-1].update(marcador_px=marker,marca_5_px_aproximada=230,pixeles_dorados_verticales=count)
out=dict(pieza='E-0014-36',total=len(rows),coinciden=sum(v['coincide'] for v in rows),discrepancias=sum(not v['coincide'] for v in rows),comprobaciones=rows,limites='Área1 y posición del modo son propiedades de las densidades declaradas,no mediciones de área de JPG. Las tres discrepancias son orden del marcador frente a marca5. Se necesita checkout con fuentes JPG para reproducir inspección de píxeles.')
Path(__file__).with_name('cuentas.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:out[k] for k in ['pieza','total','coinciden','discrepancias']}))
assert sum(not v['coincide'] for v in rows)==3
assert all(v['coincide'] for v in rows if v['tipo']!='representación')
