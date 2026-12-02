# Parches de contenido sobre una presentación descomprimida (estructura REV01), antes de fusionar.
import sys,re,os,copy,subprocess,hashlib
from lxml import etree
sys.path.insert(0,os.path.dirname(__file__))
import render
A='http://schemas.openxmlformats.org/drawingml/2006/main';P='http://schemas.openxmlformats.org/presentationml/2006/main';R='http://schemas.openxmlformats.org/officeDocument/2006/relationships'
ns={'a':A,'p':P,'r':R}; EMU=914400
def q(t,n): return '{%s}%s'%(t,n)
SK='/root/.claude/skills/synced/18ee1d86-8caa-4f95-b902-97c73e67be60_17eede12-ea23-4920-bc7d-8751b47a0916/pptx/scripts'
GOLD='#FFC247'
FIGP=('v_','visual','what')
class Slide:
    def __init__(s,X,path):
        s.X=X; s.path=path; s.tree=etree.parse(X+'/'+path); s.root=s.tree.getroot(); s.sp=s.root.find('.//p:spTree',ns)
        s.relp=X+'/'+os.path.dirname(path)+'/_rels/'+os.path.basename(path)+'.rels'; s.rels=etree.parse(s.relp)
    def shapes(s): return [e for e in s.sp if etree.QName(e).localname in('sp','pic','grpSp','cxnSp','graphicFrame')]
    def save(s):
        s.tree.write(s.X+'/'+s.path,xml_declaration=True,encoding='UTF-8',standalone=True); s.rels.write(s.relp,xml_declaration=True,encoding='UTF-8',standalone=True)
def nm(e): return e.find('.//p:cNvPr',ns).get('name')
def box(e):
    xf=e.find('.//a:xfrm',ns); o=xf.find('a:off',ns); x=xf.find('a:ext',ns); return [int(o.get('x')),int(o.get('y')),int(x.get('cx')),int(x.get('cy'))]
def setpos(e,x=None,y=None,cx=None,cy=None):
    xf=e.find('.//a:xfrm',ns); o=xf.find('a:off',ns); t=xf.find('a:ext',ns)
    if x is not None:o.set('x',str(int(x)))
    if y is not None:o.set('y',str(int(y)))
    if cx is not None:t.set('cx',str(int(cx)))
    if cy is not None:t.set('cy',str(int(cy)))
def text(e): return ''.join(t.text or '' for t in e.iter(q(A,'t')))
def settext(e,s):
    ts=list(e.iter(q(A,'t'))); ts[0].text=s
    for t in ts[1:]: t.text=''
def wrap(t,n=104):
    out=[];cur=''
    for w in t.split(' '):
        if len(cur)+len(w)+1>n and cur: out.append(cur); cur=w
        else: cur=(cur+' '+w).strip()
    out.append(cur); return '\n'.join(out)
class Deck:
    def __init__(s,X):
        s.X=X; s.load(); s.n=0
    def load(s):
        pres=etree.parse(s.X+'/ppt/presentation.xml'); rels=etree.parse(s.X+'/ppt/_rels/presentation.xml.rels')
        rm={r.get('Id'):(r.get('Target').lstrip('/') if r.get('Target').startswith('/') else 'ppt/'+r.get('Target')) for r in rels.getroot()}
        s.slides=[Slide(s.X,rm[e.get(q(R,'id'))]) for e in pres.getroot().find('p:sldIdLst',ns)]
    def save(s):
        for sl in s.slides: sl.save()
    # --- estructura de pasos
    def steps(s,sl):
        sh=sl.shapes(); bands=[e for e in sh if nm(e).startswith(('step_band','focus_band'))]
        def key(b):
            d=b.find('.//p:cNvPr',ns).get('descr') or ''
            m=re.match(r'ord:([\d.]+)',d); return (float(m.group(1)) if m else box(b)[1]/EMU)
        bands.sort(key=key); out=[]
        for b in bands:
            bx=box(b); mem=[]
            for e in sh:
                n=nm(e)
                if e is b or not n.startswith(('step_circle','step_number','formula','reason')): continue
                x,y,cx,cy=box(e)
                if bx[1]-1000<=y+cy/2<=bx[1]+bx[3]+1000: mem.append(e)
            out.append((b,mem))
        return out
    def notes(s,sl):
        for r in sl.rels.getroot():
            if r.get('Type','').endswith('/notesSlide'):
                t=r.get('Target'); p=s.X+t if t.startswith('/') else os.path.normpath(os.path.join(s.X,os.path.dirname(sl.path),t))
                tr=etree.parse(p)
                for sp in tr.getroot().iter(q(P,'sp')):
                    ph=sp.find('.//p:ph',ns)
                    if ph is not None and ph.get('type')=='body': return p,tr,sp.find('p:txBody',ns)
        return None,None,None
    def note_lines(s,sl):
        p,tr,tb=s.notes(sl)
        return [''.join(t.text or '' for t in x.iter(q(A,'t'))) for x in tb.findall(q(A,'p'))] if tb is not None else []
    def set_note_lines(s,sl,lines):
        p,tr,tb=s.notes(sl)
        if tb is None: return
        for x in tb.findall(q(A,'p')): tb.remove(x)
        for ln in lines:
            e=etree.SubElement(tb,q(A,'p'),nsmap={'a':A}); r=etree.SubElement(e,q(A,'r')); t=etree.SubElement(r,q(A,'t')); t.text=ln
        tr.write(p,xml_declaration=True,encoding='UTF-8',standalone=True)
    def latex_of(s,sl):
        ls=s.note_lines(sl)[6:]; n=len(s.steps(sl)); return [ls[3*k] if 3*k<len(ls) else None for k in range(n)]
    def find(s,latex,title=None,nth=0):
        hits=[]
        for i,sl in enumerate(s.slides):
            if title and title not in s.title(sl): continue
            for k,l in enumerate(s.latex_of(sl)):
                if l is not None and l.replace(' ','')==latex.replace(' ',''): hits.append((i,k))
        if len(hits)<=nth: raise SystemExit(f'ANCLA NO ENCONTRADA: {latex!r} {title!r} ({len(hits)} coincidencias)')
        if len(hits)>1 and title is None and nth==0: print('  aviso: ancla repetida',latex,[(a+1,b) for a,b in hits])
        return hits[nth]
    def title(s,sl):
        for e in sl.shapes():
            if nm(e).startswith('headline'): return text(e)
        return ''
    # --- medios
    def add_image(s,sl,im):
        s.n+=1; name=f'gen_{s.n:04d}.png'; im.save(s.X+'/ppt/media/'+name)
        rid=f'rGen{s.n}'
        e=etree.SubElement(sl.rels.getroot(),'{http://schemas.openxmlformats.org/package/2006/relationships}Relationship'); e.set('Type','http://schemas.openxmlformats.org/officeDocument/2006/relationships/image'); e.set('Target','/ppt/media/'+name); e.set('Id',rid)
        return rid
    def set_pic(s,sl,pic,im,dpi,pad=4,maxw=None):
        from PIL import Image
        M=Image.new('RGBA',(im.width+2*pad,im.height+2*pad),(255,255,255,0)); M.alpha_composite(im,(pad,pad))
        rid=s.add_image(sl,M); pic.find('.//a:blip',ns).set(q(R,'embed'),rid)
        cx=M.width/dpi*EMU; cy=M.height/dpi*EMU
        if maxw and cx>maxw: cy=cy*maxw/cx; cx=maxw
        setpos(pic,cx=cx,cy=cy)
    def is_gold(s,b):
        return 'FFC247' in etree.tostring(b).decode().upper()
    # --- operaciones
    def insert_after(s,anchor,new,before=False):
        """new: lista de (latex, razón). Inserta tras el paso ancla (o antes si before)."""
        i,k=anchor; sl=s.slides[i]; st=s.steps(sl); lines=s.note_lines(sl); head,body=lines[:6],lines[6:]
        n0=len(st); tri=[body[3*j:3*j+3] for j in range(n0)]; tail=body[3*n0:]
        # orden explícito
        for j,(b,mem) in enumerate(st):
            if not (b.find('.//p:cNvPr',ns).get('descr') or '').startswith('ord:'): b.find('.//p:cNvPr',ns).set('descr',f'ord:{j+1}')
        tb,tmem=st[k]
        def _o(b): return float(re.match(r'ord:([\d.]+)',b.find('.//p:cNvPr',ns).get('descr')).group(1))
        hi=_o(tb) if before else (_o(st[k+1][0]) if k+1<len(st) else _o(tb)+1); lo=(_o(st[k-1][0]) if k>0 else 0.0) if before else _o(tb)
        ids=[int(c.get('id')) for c in sl.sp.iter(q(P,'cNvPr'))]; nid=max(ids)+500
        # plantilla de razón en texto (si existe en la lámina) 
        for m,(lat,rea) in enumerate(new):
            y=int((7.0+2.0*(s.n%40))*EMU); dy=y-box(tb)[1]
            els=[copy.deepcopy(tb)]+[copy.deepcopy(e) for e in tmem]
            gold=False
            prev=tb
            for e in els:
                nid+=1; e.find('.//p:cNvPr',ns).set('id',str(nid)); setpos(e,y=box(e)[1]+dy)
                prev.addnext(e); prev=e
            nb=els[0]; nb.find('.//p:cNvPr',ns).set('descr',f'ord:{lo+(hi-lo)*(m+1)/(len(new)+1):.6f}'); nb.find('.//p:cNvPr',ns).set('title',lat+'\u241f'+rea)
            gold=s.is_gold(tb)
            for e in els[1:]:
                n=nm(e)
                if n.startswith('formula'):
                    h0=box(e)[3]; s.set_pic(sl,e,render.formula(lat,color=(GOLD if gold else '#FFFFFF'),fs=28.6),128,maxw=s.fit(nb,e))
                    bx_=box(e)
                    if bx_[3]>0.74*EMU: setpos(e,cx=bx_[2]*0.74*EMU/bx_[3],cy=0.74*EMU)
                    extra=max(0,box(e)[3]-h0)
                    if extra:
                        for r_ in els[1:]:
                            if nm(r_).startswith('reason'): setpos(r_,y=box(r_)[1]+extra)
                elif n.startswith('reason'):
                    if etree.QName(e).localname=='pic':
                        s.set_pic(sl,e,s.reason_im(rea,s.fit(nb,e)),192)
                    else:
                        if '$' in rea: s.reason_to_pic(sl,e,els,rea,nb)
                        else: settext(e,rea)
            tri.insert(k+(0 if before else 1)+m,[lat,rea,''])
        s.set_note_lines(sl,head+[x for t in tri for x in t]+tail)
        s.renumber(i,len(new))
        s.touched=getattr(s,'touched',{}); s.touched[sl.path]=s.touched.get(sl.path,0)+len(new)
    def renumber(s,i,m):
        # renumera los pasos de la lámina i y desplaza +m los de las láminas siguientes de la misma secuencia
        def nums(sl): 
            out=[]
            for b,mem in s.steps(sl):
                for e in mem:
                    if nm(e).startswith('step_number'): out.append(e)
            return out
        ns_=nums(s.slides[i]); 
        if not ns_: return
        first=min(int(text(e)) for e in ns_ if text(e).isdigit()); old_last=first+len(ns_)-m-1
        for j,e in enumerate(ns_): settext(e,str(first+j))
        exp=old_last+1; j=i+1
        while j<len(s.slides):
            nn=nums(s.slides[j])
            if not nn or not text(nn[0]).isdigit() or int(text(nn[0]))!=exp: break
            for e in nn: settext(e,str(int(text(e))+m))
            exp+=len(nn); j+=1
    def set_reason(s,anchor,rea):
        i,k=anchor; sl=s.slides[i]; b,mem=s.steps(sl)[k]
        for e in mem:
            if nm(e).startswith('reason'):
                if etree.QName(e).localname=='pic': s.set_pic(sl,e,s.reason_im(rea,s.fit(b,e)),192)
                else:
                    if '$' in rea: s.reason_to_pic(sl,e,mem,rea,b)
                    else: settext(e,rea)
        ls=s.note_lines(sl)
        if len(ls)>6+3*k+1: ls[6+3*k+1]=rea; s.set_note_lines(sl,ls)
    def set_formula(s,anchor,lat):
        i,k=anchor; sl=s.slides[i]; b,mem=s.steps(sl)[k]
        for e in mem:
            if nm(e).startswith('formula'): s.set_pic(sl,e,render.formula(lat,color=(GOLD if s.is_gold(b) else '#FFFFFF'),fs=28.6),128,maxw=s.fit(b,e))
        ls=s.note_lines(sl)
        if len(ls)>6+3*k: ls[6+3*k]=lat; s.set_note_lines(sl,ls)
    def set_reading(s,i,rea,which=0):
        sl=s.slides[i]; rs=[e for e in sl.shapes() if nm(e).startswith('reading')]
        e=rs[which]
        if etree.QName(e).localname=='pic':
            import render as rr
            im=rr._draw(rr.norm(wrap(rea)),rr.REASON,13.8,192,'cm','Liberation Sans'); s.set_pic(sl,e,im,192)
        else: settext(e,rea)

    def add_containers(s,i,n):
        """Agrega n láminas contenedoras (copias vacías de la lámina i) justo después de ella."""
        s.save(); name=os.path.basename(s.slides[i].path)
        for _ in range(n):
            subprocess.run(['python3',SK+'/add_slide.py',s.X,name,'--after',name],check=True,capture_output=True)
            pp=s.X+'/ppt/presentation.xml'; t=open(pp,encoding='utf8').read()
            t=re.sub(r'<p:sldId (id="\d+") (r:id="[^"]+")\s*/>',r'<p:sldId \1 \2 xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"/>',t)
            open(pp,'w',encoding='utf8').write(t)
        s.load()
        for sl in s.slides[i+1:i+1+n]:
            for e in sl.shapes():
                if nm(e).startswith(('step_','formula','reason','reading','answer','focus')): e.getparent().remove(e)
                elif nm(e).startswith('headline'): e.find('.//p:cNvPr',ns).set('descr','container')
            tm=sl.root.find('p:timing',ns)
            if tm is not None: sl.root.remove(tm)
            sl.save()

    def reason_to_pic(s,sl,e,els,rea,band=None):
        f=[x for x in els if nm(x).startswith('formula')][0]; n=copy.deepcopy(f)
        c=n.find('.//p:cNvPr',ns); c.set('name',nm(e)); c.set('id',e.find('.//p:cNvPr',ns).get('id'))
        bx=box(e); setpos(n,x=bx[0]+int(0.05*EMU),y=bx[1]+int(0.04*EMU)); e.addnext(n); e.getparent().remove(e)
        if e in els: els[els.index(e)]=n
        s.set_pic(sl,n,(s.reason_im(rea,s.fit(band,n)) if band is not None else render.reason(rea,fs=15.6)),192)
    def new_sequence(s,template,after,title,steps,extra=None):
        """Secuencia nueva de láminas de pasos con título propio, después de la lámina `after` (índices 0-based).
        template: (i,k) paso que sirve de molde."""
        ti,tk=template; n=(extra if extra is not None else (len(steps)+2)//3+1)
        s.add_containers(ti,n)
        # mover los contenedores tras `after`
        pres=etree.parse(s.X+'/ppt/presentation.xml'); lst=pres.getroot().find('p:sldIdLst',ns); els=list(lst)
        mov=els[ti+1:ti+1+n]; ref=els[after]
        for m in mov: lst.remove(m)
        for m in reversed(mov): ref.addnext(m)
        pres.write(s.X+'/ppt/presentation.xml',xml_declaration=True,encoding='UTF-8',standalone=True); s.load()
        a=after if after<ti else after-n   # índice de `after` tras mover
        first=a+1; tsl=s.slides[ti if ti<=a else ti+n]; cont=s.slides[first:first+n]
        for c in cont:
            for e in c.shapes():
                if nm(e).startswith(('headline')): settext(e,title+' · 1')
                if nm(e).startswith(FIGP+('question','hint')): e.getparent().remove(e)
        c0=cont[0]; tb,tmem=s.steps(tsl)[tk]; anchor=[e for e in c0.shapes() if nm(e).startswith('credit')][0]
        ids=[int(c.get('id')) for c in c0.sp.iter(q(P,'cNvPr'))]; nid=max(ids)+500
        bx=box(tb); X0=int(0.6*EMU); W=int(8.9*EMU)
        for m,(lat,rea) in enumerate(steps):
            y=int((7.0+2.0*m)*EMU); dy=y-box(tb)[1]; gold=(m%2==1)
            els=[copy.deepcopy(tb)]+[copy.deepcopy(e) for e in tmem]
            for e in els:
                nid+=1; e.find('.//p:cNvPr',ns).set('id',str(nid)); setpos(e,y=box(e)[1]+dy); anchor.addprevious(e)
            nb=els[0]; nb.find('.//p:cNvPr',ns).set('descr',f'ord:{m}'); nb.find('.//p:cNvPr',ns).set('title',lat+'\u241f'+rea)
            for c in nb.iter(q(A,'srgbClr')):
                if c.get('val').upper() in ('FFC247','8A1F2D'): c.set('val','FFC247' if gold else '8A1F2D')
            for e in list(els[1:]):
                n_=nm(e)
                if n_.startswith('step_number'): settext(e,str(m+1))
                elif n_.startswith('formula'):
                    h0=box(e)[3]; s.set_pic(c0,e,render.formula(lat,color=(GOLD if gold else '#FFFFFF'),fs=28.6),128,maxw=s.fit(nb,e)); bx_=box(e)
                    if bx_[3]>0.74*EMU: setpos(e,cx=bx_[2]*0.74*EMU/bx_[3],cy=0.74*EMU)
                    extra=max(0,box(e)[3]-h0)
                    if extra:
                        for r_ in els[1:]:
                            if nm(r_).startswith('reason'): setpos(r_,y=box(r_)[1]+extra)
                elif n_.startswith('reason'):
                    if etree.QName(e).localname=='pic': s.set_pic(c0,e,s.reason_im(rea,s.fit(nb,e)),192)
                    elif '$' in rea: s.reason_to_pic(c0,e,els,rea,nb)
                    else: settext(e,rea)
        for e in c0.shapes():
            if nm(e).startswith('headline'): e.find('.//p:cNvPr',ns).attrib.pop('descr',None)
        s.save(); s.load()
        return first

    def ensure_containers(s):
        for path,m in list(getattr(s,'touched',{}).items()):
            i=[k for k,sl in enumerate(s.slides) if sl.path==path][0]
            s.add_containers(i,(m+1)//2+1)

    def fit(s,band,el):
        bx=box(band); ex=box(el); return bx[2]-(ex[0]-bx[0])-int(0.12*EMU)
    def reason_im(s,rea,maxw):
        w_in=maxw/EMU; n=max(12,int(w_in/0.098))
        while True:
            im=render.reason(wrapm(rea,n),fs=15.6)
            if im.width/192<=w_in or n<=12: return im
            n-=2
def wrapm(t,n):
    toks=re.findall(r'\$[^$]*\$[.,;:]?|\S+',t); out=[];cur=''
    for w in toks:
        L=len(re.sub(r'\\[a-zA-Z]+|[{}$^_]','',cur+' '+w))
        if L>n and cur: out.append(cur); cur=w
        else: cur=(cur+' '+w).strip()
    out.append(cur); return '\n'.join(out)

def _idx(s,title,last=True):
    h=[i for i,sl in enumerate(s.slides) if title in s.title(sl)]
    if not h: raise SystemExit('TÍTULO NO ENCONTRADO: '+title)
    return h[-1] if last else h[0]
Deck.idx=_idx

def _tag_all(s):
    for sl in s.slides:
        ls=s.note_lines(sl)[6:]
        for k,(b,mem) in enumerate(s.steps(sl)):
            c=b.find('.//p:cNvPr',ns)
            if c.get('title') is None and 3*k+1<len(ls): c.set('title',ls[3*k]+'\u241f'+ls[3*k+1])
    s.save()
Deck.tag_all=_tag_all
