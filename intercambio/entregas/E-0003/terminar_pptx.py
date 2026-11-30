"""Inserta Office Math (editable) y entradas por clic en la base de Artifact Tool."""
from pathlib import Path
from lxml import etree as E
from zipfile import ZipFile,ZIP_DEFLATED
from copy import deepcopy
import json
D=Path(__file__).parent;M=json.loads((D/'_build/mapa_pptx.json').read_text());C=json.loads((D/'ecuaciones_v7.json').read_text());J=json.loads((D/'modelo_v7.json').read_text())
ns={'p':'http://schemas.openxmlformats.org/presentationml/2006/main','a':'http://schemas.openxmlformats.org/drawingml/2006/main','m':'http://schemas.openxmlformats.org/officeDocument/2006/math','a14':'http://schemas.microsoft.com/office/drawing/2010/main'}
def node(tag,**kw):return E.Element('{'+ns[tag.split(':')[0]]+'}'+tag.split(':')[1],**{k:str(v) for k,v in kw.items()})
def add(par,tag,**kw):el=node(tag,**kw);par.append(el);return el
manifest=[]
with ZipFile(D/'_build/base_artifact.pptx') as source,ZipFile(D/'Integral_de_Riemann_v7_editable.pptx','w',ZIP_DEFLATED) as dest:
 for item in source.infolist():
  data=source.read(item.filename)
  if item.filename.startswith('ppt/slides/slide') and item.filename.endswith('.xml'):
   n=int(item.filename.split('slide')[-1][:-4]);root=E.fromstring(data);sp={z.find('p:nvSpPr/p:cNvPr',ns).get('name'):z for z in root.findall('.//p:sp',ns)}
   groups={};equations=0
   for ent in M[n-1]:
    shape=sp[ent['name']];sid=shape.find('p:nvSpPr/p:cNvPr',ns).get('id');step=ent['step'];groups.setdefault(step,[]).append(sid)
    if 'math' not in ent:continue
    equations+=1;tx=shape.find('p:txBody',ns)
    for p in tx.findall('a:p',ns):tx.remove(p)
    par=add(tx,'a:p');pp=add(par,'a:pPr',algn='ctr')
    dr=add(pp,'a:defRPr',sz=round(ent['size']*75),lang='es-CL');sol=add(dr,'a:solidFill');add(sol,'a:srgbClr',val='241A1C');add(dr,'a:latin',typeface='Cambria Math')
    math=node('a14:m');op=E.fromstring(C[ent['math']]['omml']);math.append(op);par.append(math)
   # All items of a logical step enter together. Previous steps remain held.
   timing=node('p:timing');tn=add(timing,'p:tnLst');par=add(tn,'p:par');ct=add(par,'p:cTn',id=1,dur='indefinite',restart='never',nodeType='tmRoot');lst=add(ct,'p:childTnLst');seq=add(lst,'p:seq',concurrent=1,nextAc='seek');main=add(seq,'p:cTn',id=2,dur='indefinite',nodeType='mainSeq');kids=add(main,'p:childTnLst');uid=3
   for step,ids in sorted(groups.items()):
    if step==1:continue
    outer=add(kids,'p:par');oc=add(outer,'p:cTn',id=uid,fill='hold');uid+=1;conds=add(oc,'p:stCondLst');add(conds,'p:cond',delay='indefinite');inside=add(oc,'p:childTnLst')
    for ii,sid in enumerate(ids):
     p=add(inside,'p:par');cn=add(p,'p:cTn',id=uid,presetID=10,presetClass='entr',presetSubtype=0,fill='hold',nodeType='clickEffect' if ii==0 else 'withEffect');uid+=1;sc=add(cn,'p:stCondLst');add(sc,'p:cond',delay=0);cl=add(cn,'p:childTnLst')
     st=add(cl,'p:set');beh=add(st,'p:cBhvr');ct=add(beh,'p:cTn',id=uid,dur=1,fill='hold');uid+=1;cnd=add(ct,'p:stCondLst');add(cnd,'p:cond',delay=0);tgt=add(beh,'p:tgtEl');add(tgt,'p:spTgt',spid=sid);names=add(beh,'p:attrNameLst');nm=add(names,'p:attrName');nm.text='style.visibility';to=add(st,'p:to');add(to,'p:strVal',val='visible')
     effect=add(cl,'p:animEffect',transition='in',filter='fade');beh=add(effect,'p:cBhvr');add(beh,'p:cTn',id=uid,dur=600,fill='hold');uid+=1;tgt=add(beh,'p:tgtEl');add(tgt,'p:spTgt',spid=sid)
   for tag,evt in [('p:prevCondLst','onPrev'),('p:nextCondLst','onNext')]:
    co=add(seq,tag);cn=add(co,'p:cond',evt=evt,delay=0);tgt=add(cn,'p:tgtEl');add(tgt,'p:sldTgt')
   old=root.find('p:timing',ns)
   if old is not None:root.remove(old)
   if len(groups)>1:root.append(timing)
   data=E.tostring(root,xml_declaration=True,encoding='UTF-8',standalone=True)
   manifest.append({'slide':n,'steps':len(J['slides'][n-1]['blocks']),'animatedSteps':len([x for x in groups if x>1]),'equations':equations,'groups':groups})
  dest.writestr(item,data)
(D/'mapa_equivalencia_v7.json').write_text(json.dumps(sorted(manifest,key=lambda x:x['slide']),ensure_ascii=False,indent=2))
print('PPTX editable:',len(manifest),'láminas;',sum(x['equations'] for x in manifest),'ecuaciones OMML')
