"""Pruebas estructurales y matemáticas reproducibles. No sustituyen PowerPoint/navegador."""
from pathlib import Path
from lxml import etree as E,html as H
from zipfile import ZipFile
import json,hashlib
import sympy as S
D=Path(__file__).parent;J=json.loads((D/'modelo_v7.json').read_text());cache=json.loads((D/'ecuaciones_v7.json').read_text());maps=json.loads((D/'mapa_equivalencia_v7.json').read_text())
ns={'p':'http://schemas.openxmlformats.org/presentationml/2006/main','a':'http://schemas.openxmlformats.org/drawingml/2006/main','m':'http://schemas.openxmlformats.org/officeDocument/2006/math'}
results=[]
def ck(name,a,b):
 ok=S.simplify(a-b)==0
 results.append({'caso':name,'resultado':str(a),'esperado':str(b),'coincide':bool(ok)})
 assert ok,(name,a,b)
n,i=S.symbols('n i',positive=True,integer=True);x=S.symbols('x',real=True)
form=n*(n+1)*(2*n+1)/6
ck('inducción suma de cuadrados',form+(n+1)**2,((n+1)*(n+2)*(2*n+3))/6)
ck('factor del paso inductivo',n*(2*n+1)+6*(n+1),(n+2)*(2*n+3))
for q in [1,2,3,4,5,8,10,16,20,32,40,64,100,1000]:
 R=sum((S.Rational(2*j,q))**2*S.Rational(2,q) for j in range(1,q+1))
 L=sum((S.Rational(2*(j-1),q))**2*S.Rational(2,q) for j in range(1,q+1))
 ck('S derecha n='+str(q),R,S.Rational(8,3)+S.Rational(4,q)+S.Rational(4,3*q*q))
 ck('U-L n='+str(q),R-L,S.Rational(8,q))
for q in [4,8,16,32,64]:
 P=[2*S.Rational(j,q)**2 for j in range(q+1)]
 ck('malla desigual n='+str(q),max(P[j]-P[j-1] for j in range(1,q+1)),S.Rational(2*(2*q-1),q*q))
 integral_mid=sum(((P[j]+P[j-1])/2)**2*(P[j]-P[j-1]) for j in range(1,q+1))
 # Independent error identity for a quadratic on each small interval.
 exact=S.Rational(8,3)-sum((P[j]-P[j-1])**3/S.Integer(12) for j in range(1,q+1))
 ck('suma no uniforme n='+str(q),integral_mid,exact)
ck('integral por primitiva',S.integrate(x*x,(x,0,2)),S.Rational(8,3))
ck('suma central cuatro',sum(((S.Rational(j,2)+S.Rational(j-1,2))/2)**2/S.Integer(2) for j in range(1,5)),S.Rational(21,8))
ck('discos A',S.integrate(S.pi*4,(x,0,3)),12*S.pi)
ck('arandelas B',S.integrate(S.pi*(4-1),(x,0,3)),9*S.pi)
ck('trabajo C integral',S.integrate(40*x,(x,0,S.Rational(1,2))),S.Integer(5))
ck('trabajo C triángulo',S.Rational(1,2)*20/2,S.Integer(5))
ck('valor medio',S.Rational(8,3)/2,S.Rational(4,3))
assert len(J['slides'])==33
html_sections={}
for filename,start,end in [('clase-1_v7.html',1,9),('clase-2_v7.html',10,17),('clase-3_v7.html',18,23),('clase-4_v7.html',24,33),('completa_v7.html',1,33)]:
 h=H.parse(str(D/filename));articles=h.xpath('//article');assert len(articles)==end-start+1
 assert not h.xpath('//img')
 assert not h.xpath('//script[starts-with(@src,"http")]')
 assert not h.xpath('//link[starts-with(@href,"http")]')
 for article,s in zip(articles,J['slides'][start-1:end]):
  assert article.get('id')=='lamina-'+str(s['id'])
  blocks=article.xpath('.//section[contains(@class,"step")]');assert len(blocks)==len(s['blocks'])
  for b,b0 in zip(blocks,s['blocks']):
   assert b0['text'] in ''.join(b.itertext())
  assert len(article.xpath('.//*[local-name()="math"]'))==sum(1 for b in s['blocks'] if 'math'in b)+sum(len(row) for b in s['blocks'] for row in b.get('table',[]))+sum(1 for p in s['primitives'] if p['type']=='math')
  html_sections[s['id']]=article
ppt_text=[];n_eq=0;animation_targets=0
with ZipFile(D/'Integral_de_Riemann_v7_editable.pptx') as z:
 assert len([n for n in z.namelist() if n.startswith('ppt/slides/slide') and n.endswith('.xml')])==33
 for s,map0 in zip(J['slides'],maps):
  r=E.fromstring(z.read('ppt/slides/slide'+str(s['id'])+'.xml'));text=' '.join(r.xpath('//a:t/text()',namespaces=ns));ppt_text.append(text)
  assert 'FORMULA' not in text
  for b in s['blocks']:assert b['text'] in text
  equations=r.findall('.//m:oMath',ns);assert len(equations)==map0['equations'];n_eq+=len(equations)
  shapeids={sp.get('id') for sp in r.findall('.//p:cNvPr',ns)}
  for target in r.findall('.//p:spTgt',ns):assert target.get('spid') in shapeids;animation_targets+=1
  for step,ids in map0['groups'].items():assert len(ids)==len(set(ids))
  assert r.find('.//p:pic',ns) is None
 assert 'Fin' in ppt_text[-1] and 'Muchas gracias' in ppt_text[-1]
assert n_eq==sum(len(a.xpath('.//*[local-name()="math"]')) for a in html_sections.values())
report={'version':'v7','slides':33,'steps':sum(len(s['blocks']) for s in J['slides']),'mathml_omml_occurrences':n_eq,'animation_target_references':animation_targets,'math_cases':results,'all_math_cases_match':True,'shared_source_sha256':hashlib.sha256((D/'modelo_v7.json').read_bytes()).hexdigest(),'limits':['No reproduce exactamente la fuente original v6: no estaba disponible su generador.','Sin ejecución de la presentación en PowerPoint ni prueba de navegador real.','Sin logotipo oficial.','Una revisión cruzada por Claude sigue pendiente.']}
(D/'verificacion_v7.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
print(len(results),'casos exactos coinciden; 33 láminas,',n_eq,'ecuaciones nativas y',report['steps'],'pasos coinciden en ambos formatos')
