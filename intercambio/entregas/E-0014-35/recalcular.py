"""Estadística integral REV05. Python 3 + SymPy. Incluye discrepancias de representación."""
import sympy as s
import statistics as st
import math,json
from pathlib import Path
rows=[]
def ck(l,desc,v,w,tipo='cuenta'):
 v,w=s.sympify(v),s.sympify(w)
 rows.append(dict(lamina=l,cuenta=desc,obtenido=str(v),esperado=str(w),coincide=bool(v==w or s.simplify(v-w)==0),tipo=tipo))
def rd(l,desc,v,w,n):ck(l,desc,s.Rational(str(round(float(v),n))),s.Rational(str(w)))
ck('2','total transporte',5+3+2,10)
ck('3','total grupos',12+8,20);ck('3','proporción condicional',s.Rational(7,12),s.Rational(7,12));rd('3','redondeo proporción',s.Rational(7,12),.583,3)
ck('3','decimal a porcentaje',s.Rational(583,1000)*100,s.Rational(583,10))
ck('4','observaciones',1+2+2+1,6)
ck('5','total frecuencias',2+5+7+3,17)
for v,stem,leaf in [(12,1,2),(14,1,4),(17,1,7),(21,2,1),(23,2,3)]:
 ck('6','tallo dato'+str(v),v//10,stem);ck('6','hoja dato'+str(v),v%10,leaf)
ck('8–9','suma',2+4+6,12);ck('9','media',s.Rational(2+4+6,3),4)
ck('10','mediana',st.median([2,9,4,3,5]),4);ck('11','moda',st.mode([2,3,3,4,5]),3)
ck('12','Q1 mitades',st.median([1,2,3,4]),s.Rational(5,2));ck('12','Q3 mitades',st.median([5,6,7,8]),s.Rational(13,2));ck('12','RIQ',s.Rational(13,2)-s.Rational(5,2),4)
for v,d,q in [(2,-2,4),(4,0,0),(6,2,4)]:ck('13–14','desviación '+str(v),v-4,d);ck('14','cuadrado '+str(v),(v-4)**2,q)
ck('14','suma cuadrados',4+0+4,8);rd('14','varianza población',s.Rational(8,3),2.67,2);rd('15','desviación población',s.sqrt(s.Rational(8,3)),1.63,2)
ck('16','n-1',3-1,2);ck('16','varianza muestra',s.Rational(8,2),4);ck('16','desviación muestra',s.sqrt(4),2)
ck('18','75% de20',s.Rational(75,100)*20,15)
for n,approx,dig in [(1,68,0),(2,95,0),(3,99.7,1)]:rd('20','porcentaje normal central '+str(n),100*math.erf(n/math.sqrt(2)),approx,dig)
ck('21','diferencia80-60',80-60,20);ck('21','Z',s.Rational(80-60,10),2)
ck('22','media trasladada',s.Rational(12+14+16,3),14);ck('22','varianza trasladada',(s.Integer(12-14)**2+0+s.Integer(16-14)**2)/3,s.Rational(8,3))
ck('25','residuo',7-6,1);ck('25','cuadrado residuo',(7-6)**2,1)
A={2,4,6};B={4,5,6}
ck('28','probabilidad par',s.Rational(len(A),6),s.Rational(1,2));ck('29','intersección',len(A&B),2);ck('29','unión',s.Rational(3+3-2,6),s.Rational(len(A|B),6))
ck('30','condicional',s.Rational(len({4,6}),len(A)),s.Rational(2,3));ck('31','dos caras',s.Rational(1,2)**2,s.Rational(1,4));ck('32','frecuencia relativa',s.Rational(6,10),s.Rational(3,5))
ck('33','producto opciones',2*2,4);ck('33','factorial',s.factorial(3),6);ck('34','permutaciones',3*2,6);ck('34','combinaciones',s.Rational(6,2),3)
pmf=[s.Rational(1,4),s.Rational(1,2),s.Rational(1,4)]
ck('37','esperanza',sum(i*pmf[i] for i in range(3)),1)
ck('38','probabilidad1',s.binomial(2,1)*s.Rational(1,2)**2,s.Rational(1,2));ck('38','media',2*s.Rational(1,2),1);ck('38','varianza',2*s.Rational(1,2)**2,s.Rational(1,2))
for i in [1,2,3]:ck('39','geométrica ensayo'+str(i),s.Rational(1,2)**i,s.Rational(1,2**i))
rd('40','Poisson P0',s.exp(-2),.135,3)
ck('41','suma esperanzas',4+6,10);ck('42','densidad uniforme',s.Rational(1,10),s.Rational(1,10));ck('42','probabilidad2a5',s.Rational(5-2,10),s.Rational(3,10))
rd('43','cola exponencial',s.exp(-s.Rational(1,2)*2),.368,3)
Phi=lambda z:(1+math.erf(z/math.sqrt(2)))/2
rd('44','Phi1',Phi(1),.8413,4);ck('44','resta tabla',1-s.Rational(8413,10000),s.Rational(1587,10000));ck('44','porcentaje',s.Rational(1587,10000)*100,s.Rational(1587,100))
ck('45','media binomial',100*s.Rational(1,2),50);ck('45','varianza binomial',100*s.Rational(1,2)**2,25);ck('45','sigma',s.sqrt(25),5);ck('45','z con continuidad',(s.Rational(111,2)-50)/5,s.Rational(11,10))
ck('46','media muestraA',s.Rational(2+4,2),3);ck('46','media muestraB',s.Rational(4+6,2),5)
ck('47','raíz n',s.sqrt(36),6);ck('47','SE',s.Rational(12,6),2)
ck('48','proporción muestraA',s.Rational(12,20),s.Rational(3,5));ck('48','proporción muestraB',s.Rational(10,20),s.Rational(1,2))
margin=s.Rational(196,100)*2
ck('49','margen',margin,s.Rational(392,100));ck('49','límite inferior',50-margin,s.Rational(4608,100));ck('49','límite superior',50+margin,s.Rational(5392,100))
ck('50','raíz144',s.sqrt(144),12);ck('50','SE nuevo',s.Rational(12,12),1)
se=s.sqrt(s.Rational(6,10)*s.Rational(4,10)/100)
rd('51','SE proporción',se,.049,3);rd('51','margen proporción',s.Rational(196,100)*se,.096,3)
rd('51','límite inferior',s.Rational(6,10)-s.Rational(196,100)*se,.504,3);rd('51','límite superior',s.Rational(6,10)+s.Rational(196,100)*se,.696,3)
ck('53','Z media',(54-50)/s.Integer(2),2);rd('53–54','p bilateral normal',2*(1-Phi(2)),.0455,4)
ck('54','SE nulo proporción',s.sqrt(s.Rational(1,2)**2/100),s.Rational(5,100));ck('54','Z proporción',(s.Rational(6,10)-s.Rational(5,10))/s.Rational(5,100),2)
ck('56','diferencia medias',54-50,4);ck('56','límite inferior',4-margin,s.Rational(8,100));ck('56','límite superior',4+margin,s.Rational(792,100))
se2=s.sqrt(s.Rational(6,10)*s.Rational(4,10)/100+s.Rational(4,10)*s.Rational(6,10)/100)
ck('57','diferencia proporciones',s.Rational(6,10)-s.Rational(4,10),s.Rational(2,10));rd('57','SE no combinado',se2,.0693,4)
rd('57','límite inferior',s.Rational(2,10)-s.Rational(196,100)*se2,.064,3);rd('57','límite superior',s.Rational(2,10)+s.Rational(196,100)*se2,.336,3)
ck('58','chi cuadrada',s.Rational((12-10)**2,10)+s.Rational((8-10)**2,10),s.Rational(8,10));ck('59','esperado celda',s.Rational(10*12,20),6)
ck('61','t pendiente',(2-0)/s.Rational(1,2),4)
# Datos leídos en figuras. Se comparan abscisas/escala con el caso escrito,
# no se inventan fórmulas a partir de píxeles ni alturas de muestra desconocida.
for slide in ['35','38']:
 for observed,expected in [(1,0),(2,1),(3,2)]:ck(slide,'abscisa visible '+str(observed),observed,expected,'representación')
for observed,expected in zip(range(1,7),range(6)):ck('40','abscisa visible '+str(observed),observed,expected,'representación')
ck('42','altura visible uniforme frente a densidad escrita',1,s.Rational(1,10),'representación')
ck('45','centro visible de gráfico frente a media escrita',4,50,'representación')
out=dict(pieza='E-0014-35',total=len(rows),coinciden=sum(v['coincide'] for v in rows),discrepancias=sum(not v['coincide'] for v in rows),comprobaciones=rows,limites='Discrepancias marcadas representación corresponden a ejes/escala del JPG frente al modelo escrito. Cuentas numéricas de texto coinciden con redondeo indicado. No valida condiciones de muestreo no declaradas ni vídeos/edición.')
Path(__file__).with_name('cuentas.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:out[k] for k in ['pieza','total','coinciden','discrepancias']}))
assert sum(not v['coincide'] for v in rows)==14
assert all(v['coincide'] for v in rows if v['tipo']!='representación')
