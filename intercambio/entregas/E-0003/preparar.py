"""Prepara ecuaciones nativas y diagramas compartidos, sin rasterizar matemáticas."""
from pathlib import Path
from lxml import etree
from zipfile import ZipFile
import json,subprocess,math,html,re
D=Path(__file__).parent;J=json.loads((D/'fuente_v7.json').read_text());E={}
C={'green':'#2e6b3e','blue':'#1f5f8a','khaki':'#a85f00','wine':'#8a1f2d','ink':'#241a1c','gray':'#6d5f62'}
def canon(x):
 x=re.sub(r'(?<![\w}])(\d+)/(\d+)(?![\w{])',r'\\frac{\1}{\2}',x)
 return x
for s in J['slides']:
 for b in s['blocks']:
  if b.get('math'):b['math']=canon(b['math'])
  if b.get('table'):b['table']=[[canon(c) for c in row] for row in b['table']]
# Diagram primitives use one coordinate system for HTML and native PPT shapes.
def diagram(g):
 z=[]
 def ln(x1,y1,x2,y2,co='gray',step=1,dash=False):z.append(dict(type='path',points=[[x1,y1],[x2,y2]],stroke=C.get(co,co),width=1.3,step=step,dash=dash))
 def path(points,co='blue',fill=None,step=1,width=2):z.append(dict(type='path',points=points,stroke=C.get(co,co),fill=C.get(fill,fill),width=width,step=step))
 def box(x,y,w,h,co='khaki',step=2):z.append(dict(type='rect',x=x,y=y,w=w,h=h,fill=C.get(co,co)+'26',stroke=C.get(co,co),step=step))
 def eq(tex,x,y,w=160,h=35,step=1):z.append(dict(type='math',math=tex,x=x,y=y,w=w,h=h,step=step))
 kind=g['kind'];n=g.get('n',4)
 if kind in ['disks','washers']:
  # Exact cylinder example in oblique projection; each disk remains as a slice.
  cy=185;rx=21;ry=92
  for q in range(n):
   xx=88+q*64;pts=[[xx+rx*math.cos(j*math.tau/48),cy+ry*math.sin(j*math.tau/48)] for j in range(49)]
   path(pts,'khaki','khaki',2,1)
   if kind=='washers':path([[xx+rx*.5*math.cos(j*math.tau/48),cy+ry*.5*math.sin(j*math.tau/48)] for j in range(49)],'wine','#ffffff',2,1)
  ln(50,cy,435,cy,'gray',1,True);eq(r'\text{eje de giro }x',210,cy+110,230)
  ln(88,cy,88,cy-ry,'blue',2);eq(r'R=2',22,58,85,35,2)
  if kind=='washers':ln(88,cy,88+rx*.5,cy+ry*.5,'wine',2);eq(r'r=1',100,218,90,35,2)
  # A finite slice visibly shows its thickness on body and x axis; dx is the limiting notation.
  box(190,cy-ry,26,2*ry,'blue',3);ln(190,cy+145,216,cy+145,'blue',3)
  ln(190,cy+ry,190,cy+155,'blue',3);ln(216,cy+ry,216,cy+155,'blue',3)
  eq(r'\Delta x_i\to dx',168,cy+162,175,35,3)
  ln(88,335,344,335,'gray',1);eq(r'b-a=3',260,340,150)
  # Rotation arc around the axis and arrow at its end.
  path([[418+17*math.cos(a),cy+40*math.sin(a)] for a in [j*math.pi/20 for j in range(35)]],'wine',None,1,1.4)
  path([[427,cy-29],[430,cy-42],[416,cy-39]],'wine','wine',1,1)
  eq(r'V=\sum A(c_i)\Delta x_i\ \longrightarrow\ \int A(x)\,dx',35,385,430,48,3)
  return z
 if kind=='convergence':
  xx=lambda n:50+390*(n-1)/63;yy=lambda y:350-(y-2)*42
  ln(50,350,450,350);ln(50,350,50,70);eq('n',440,352,35);eq('S_n',10,30,70)
  path([[xx(t),yy(8/3+4/t+4/(3*t*t))] for t in range(1,65)],'khaki',None,2)
  ln(50,yy(8/3),448,yy(8/3),'wine',3,True);eq(r'I=\frac83',300,yy(8/3)+12,130,38,3)
  eq(r'S_1=8',60,72,100,35,2);eq(r'S_4=\frac{15}{4}',100,250,135,35,2)
  return z
 if kind=='dirichlet':
  ln(55,335,445,335);ln(55,335,55,80);eq('x',440,343,32);eq('D(x)',5,35,90)
  ln(55,105,445,105,'khaki',2,True);ln(55,335,445,335,'blue',2,True)
  eq(r'M_i=1',250,55,130,35,2);eq(r'm_i=0',250,350,130,35,2)
  for n0 in range(1,8):ln(55+n0*390/8,335,55+n0*390/8,105,'gray',2)
  eq(r'0',35,335,30);eq('1',435,335,30)
  eq(r'\text{cotas, no una curva continua}',65,395,350,40,3)
  return z
 if kind=='levels':
  # Layer illustration is explicitly a step-function approximation to x².
  ln(55,335,445,335);ln(55,335,55,70);eq('x',440,343,30);eq('y',10,45,30)
  for j in range(4):
   y0=j;lo=math.sqrt(y0);x0=55+lo*180
   box(x0,335-(j+1)*58,55+2*180-x0,58,'khaki',2)
  path([[55+x*180,335-x*x*58] for x in [q*2/100 for q in range(101)]],'green',None,1)
  eq(r'f(x)=x^2',275,30,160);eq(r'\text{niveles de altura}',60,385,250,35,2)
  return z
 # Standard Riemann diagram, common f and exact interval for both exports.
 work=kind=='work';xmax=.5 if work else 2;ymax=20 if work else 4
 X=lambda x:55+x/xmax*360;Y=lambda y:335-y/ymax*240
 fn=(lambda x:40*x) if work else (lambda x:x*x)
 ln(55,335,445,335);ln(55,335,55,65);eq('x',437,342,35);eq('F(x)' if work else 'y',5,36,75)
 eq(r'0',35,338,30);eq(r'\frac12' if work else '2',400,338,48,40)
 path([[X(q*xmax/120),Y(fn(q*xmax/120))] for q in range(121)],'green',None,1)
 eq(r'F(x)=40x' if work else r'f(x)=x^2',225,38,220)
 p=[xmax*(q/n)**2 for q in range(n+1)] if kind=='nonuniform' else [xmax*q/n for q in range(n+1)]
 if kind in ['area','mean','work']:
  path([[X(0),Y(0)]]+[[X(q*xmax/120),Y(fn(q*xmax/120))] for q in range(121)]+[[X(xmax),Y(0)]],'khaki','khaki',2,1)
 elif kind not in ['three']:
  for j in range(1,n+1):
   l,r=p[j-1],p[j];h=fn((l+r)/2) if kind=='nonuniform' else fn(r)
   if kind=='bounds':
    box(X(l),Y(fn(l)),X(r)-X(l),Y(0)-Y(fn(l)),'green',2)
    box(X(l),Y(fn(r)),X(r)-X(l),Y(fn(l))-Y(fn(r)),'khaki',3)
   else:box(X(l),Y(h),X(r)-X(l),Y(0)-Y(h),'khaki',2)
 if kind=='three':
  for l,r,h,co in [(1,2,1,'green'),(1,2,2.25,'khaki'),(1,2,4,'wine')]:
   ln(X(l),Y(h),X(r),Y(h),co,2)
  eq(r'm_i=1',75,260,120,35,2);eq(r'f(c_i)=\frac94',235,180,145,40,2);eq(r'M_i=4',260,72,110,35,2)
 if kind=='mean':
  box(X(0),Y(4/3),360,Y(0)-Y(4/3),'blue',3);eq(r'\overline f=\frac43',110,230,155,45,3)
 # One selected strip is measured on the body and along the coordinate axis.
 j=max(1,min(n,n//2));l,r=p[j-1],p[j];q=(l+r)/2;hh=fn(r) if kind!='nonuniform' else fn(q)
 ln(X(l),Y(0)+44,X(r),Y(0)+44,'blue',2);ln(X(l),Y(0)+7,X(l),Y(0)+50,'blue',2);ln(X(r),Y(0)+7,X(r),Y(0)+50,'blue',2)
 eq(r'\Delta x_i=x_i-x_{i-1}',75,390,300,40,2)
 ln(X(l),Y(hh),X(r),Y(hh),'blue',2)
 eq(r'f(c_i)',X(r)+5,Y(hh)-45,85,40,2)
 # limiting dx is a strip, not a finite number used in exact arithmetic.
 if kind in ['area','mean','work']:
  a=xmax*.65;w=xmax*.06;box(X(a),Y(fn(a)),X(a+w)-X(a),Y(0)-Y(fn(a)),'blue',3)
  ln(X(a),350,X(a+w),350,'blue',3);eq(r'\Delta x_i\to dx',230,390,200,40,3)
 return z
for s in J['slides']:
 s['primitives']=diagram(s['graph']) if s.get('graph') else []
 for b in s['blocks']:
  for eq in ([b['math']] if 'math'in b else [])+sum(b.get('table',[]),[]):E.setdefault(eq,len(E))
 for p in s['primitives']:
  if p['type']=='math':E.setdefault(p['math'],len(E))
# Convert our own LaTeX twice with Pandoc: MathML for HTML, Office Math for PPTX.
md='\n\n'.join('$$'+e+'$$' for e in E)
(D/'_build').mkdir(exist_ok=True);tmp=D/'_build';(tmp/'ecuaciones.md').write_text(md)
subprocess.run(['pandoc',str(tmp/'ecuaciones.md'),'--mathml','-t','html5','-o',str(tmp/'ecuaciones.html')],check=True)
subprocess.run(['pandoc',str(tmp/'ecuaciones.md'),'-o',str(tmp/'ecuaciones.docx')],check=True)
from lxml import html as LH
rr=LH.parse(str(tmp/'ecuaciones.html'));mathml=rr.xpath('//*[local-name()="math"]')
z=ZipFile(tmp/'ecuaciones.docx');doc=etree.fromstring(z.read('word/document.xml'));ns={'m':'http://schemas.openxmlformats.org/officeDocument/2006/math'};office=doc.findall('.//m:oMathPara',ns)
assert len(mathml)==len(E),(len(mathml),len(E));assert len(office)==len(E),(len(office),len(E))
cache={e:{'mathml':etree.tostring(mathml[v],encoding='unicode',method='html'),'omml':etree.tostring(office[v],encoding='unicode')} for e,v in E.items()}
(D/'ecuaciones_v7.json').write_text(json.dumps(cache,ensure_ascii=False))
(D/'modelo_v7.json').write_text(json.dumps(J,ensure_ascii=False,indent=2))
print('Ecuaciones nativas:',len(E),'primitivas:',sum(len(s['primitives']) for s in J['slides']))

tex=[r"\documentclass{article}",r"\usepackage{amsmath,amssymb}",r"\begin{document}"]
for k,eq in enumerate(E,1):tex += ["% Formula "+str(k),r"\["+eq+r"\]"]
tex += [r"\end{document}"]
(D/"formulas_v7.tex").write_text("\n".join(tex))
