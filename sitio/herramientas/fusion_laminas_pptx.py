# Fusiona secuencias "Título · k" de láminas de pasos (sin figura) en menos láminas, misma letra.
import sys,re,copy,json,os,math
from lxml import etree
from PIL import ImageFont
A='http://schemas.openxmlformats.org/drawingml/2006/main';P='http://schemas.openxmlformats.org/presentationml/2006/main';R='http://schemas.openxmlformats.org/officeDocument/2006/relationships';PR='http://schemas.openxmlformats.org/package/2006/relationships'
ns={'a':A,'p':P,'r':R}
X=sys.argv[1]; EMU=914400
FONT='/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'
def q(t,n): return '{%s}%s'%(t,n)
pres=etree.parse(X+'/ppt/presentation.xml'); prels=etree.parse(X+'/ppt/_rels/presentation.xml.rels')
rm={r.get('Id'):(r.get('Target').lstrip('/') if r.get('Target').startswith('/') else 'ppt/'+r.get('Target')) for r in prels.getroot()}
sldIdLst=pres.getroot().find('p:sldIdLst',ns)
order=[(s,rm[s.get(q(R,'id'))]) for s in sldIdLst]
class S:
    def __init__(s,el,path):
        s.el=el; s.path=path; s.tree=etree.parse(X+'/'+path); s.root=s.tree.getroot(); s.sp=s.root.find('.//p:spTree',ns)
        s.relp=X+'/'+os.path.dirname(path)+'/_rels/'+os.path.basename(path)+'.rels'; s.rels=etree.parse(s.relp)
    def shapes(s): return [e for e in s.sp if etree.QName(e).localname in('sp','pic','grpSp','cxnSp','graphicFrame')]
def nm(e): return e.find('.//p:cNvPr',ns).get('name')
def box(e):
    xf=e.find('.//a:xfrm',ns); o=xf.find('a:off',ns); x=xf.find('a:ext',ns)
    return [int(o.get('x')),int(o.get('y')),int(x.get('cx')),int(x.get('cy'))]
def setpos(e,x=None,y=None,cx=None,cy=None):
    xf=e.find('.//a:xfrm',ns); o=xf.find('a:off',ns); t=xf.find('a:ext',ns)
    if x is not None:o.set('x',str(int(x)))
    if y is not None:o.set('y',str(int(y)))
    if cx is not None:t.set('cx',str(int(cx)))
    if cy is not None:t.set('cy',str(int(cy)))
def text(e): return ''.join(t.text or '' for t in e.iter(q(A,'t')))
def head(sl):
    for e in sl.shapes():
        if nm(e).startswith('headline'): return e
def textheight(e,sc=1.0):
    # alto real del texto (líneas envueltas) con su tamaño de letra
    sz=None
    for r in e.iter(q(A,'rPr'),q(A,'defRPr')):
        if r.get('sz'): sz=int(r.get('sz'))/100; 
        if sz: break
    sz=(sz or 15.75)*sc
    f=ImageFont.truetype(FONT,int(sz*10)); w=box(e)[2]/EMU*72*10
    lines=0
    for p in e.iter(q(A,'p')):
        words=''.join(t.text or '' for t in p.iter(q(A,'t'))).split(' '); cur=''; n=1
        for wd in words:
            t=(cur+' '+wd).strip()
            if f.getlength(t)>w*0.97 and cur: n+=1; cur=wd
            else: cur=t
        lines+=n
    return int(lines*sz*1.2/72*EMU)
import hashlib
FIG=('v_','visual','what')
ALLOWED=('v_','visual','what','template','nav','headline','credit','status','step_band','step_circle','step_number','formula','reason','question','hint','answer','reading')
slides=[S(el,p) for el,p in order]
def kind(sl):
    names=[nm(e) for e in sl.shapes()]
    if any(not n.startswith(ALLOWED) for n in names): return 'otro'
    h=head(sl)
    if h is not None and h.find('.//p:cNvPr',ns).get('descr')=='container': return 'pasos'
    if not any(n.startswith('step_band') for n in names): return 'otro'
    if any((e.find('.//p:cNvPr',ns).get('descr') or '').startswith('ord:') for e in sl.shapes() if nm(e).startswith('step_band')): return 'pasos'
    tm=sl.root.find('p:timing',ns)
    if tm is not None:
        idn={e.find('.//p:cNvPr',ns).get('id'):nm(e) for e in sl.shapes()}
        for x in set(re.findall(r'spid="(\d+)"',etree.tostring(tm).decode())):
            n=idn.get(x,'')
            if n.startswith(FIG) and not n.startswith('visual_frame'): return 'otro'
    return 'pasos'
def figsig(sl):
    out=[]
    for e in sl.shapes():
        if nm(e).startswith(FIG):
            t=etree.tostring(e).decode(); out.append(re.sub(r'id="[^"]*"|r:embed="[^"]*"|val="\d+"','',t))
    return hashlib.md5(''.join(out).encode()).hexdigest()
def base(sl):
    h=head(sl); t=text(h) if h is not None else ''
    return re.sub(r'\s·\s\d+$','',t)
# grupos de láminas consecutivas de pasos con el mismo título base
groups=[];i=0
while i<len(slides):
    if kind(slides[i])=='pasos':
        j=i
        while j+1<len(slides) and kind(slides[j+1])=='pasos' and base(slides[j+1])==base(slides[i]) and figsig(slides[j+1])==figsig(slides[i]): j+=1
        if j>i: groups.append((i,j))
        i=j+1
    else: i+=1
def steps_of(sl):
    sh=sl.shapes()
    def _k(e):
        m=re.match(r'ord:([\d.]+)',e.find('.//p:cNvPr',ns).get('descr') or ''); return float(m.group(1)) if m else box(e)[1]/EMU
    bands=sorted([e for e in sh if nm(e).startswith('step_band')],key=_k); out=[]
    for b in bands:
        bx=box(b); mem=[]
        for e in sh:
            n=nm(e)
            if e is b or not n.startswith(('step_circle','step_number','formula','reason')): continue
            x,y,cx,cy=box(e)
            if bx[1]-1000<=y+cy/2<=bx[1]+bx[3]+1000: mem.append(e)
        out.append((b,mem))
    extras=[e for e in sh if nm(e).startswith(('reading','answer'))]
    return out,extras
def card(b,mem,sc=1.0):
    bx=box(b); f=[e for e in mem if nm(e).startswith('formula')]; r=[e for e in mem if nm(e).startswith('reason')]
    fb=max((box(e)[1]+box(e)[3] for e in f),default=bx[1])
    pad=int(0.08*EMU)
    rh=0
    for e in r:
        h=textheight(e,sc) if etree.QName(e).localname=='sp' else box(e)[3]*sc
        rh=max(rh,h)
    r_y0=min((box(e)[1] for e in r),default=fb)
    H=(r_y0-bx[1])*sc+rh+pad*sc if r else (fb-bx[1])*sc+pad*sc
    return int(H),rh
def scale_el(e,b_y,new_y,sc):
    x,y,cx,cy=box(e)
    setpos(e,y=new_y+(y-b_y)*sc,cx=cx*sc,cy=cy*sc)
    if sc!=1.0:
        for r in e.iter(q(A,'rPr'),q(A,'defRPr'),q(A,'endParaRPr')):
            if r.get('sz'): r.set('sz',str(int(round(int(r.get('sz'))*sc))))
rid_n=[0]
def move(e,src,dst):
    # copia relaciones de imagen
    for bl in e.iter(q(A,'blip')):
        rid=bl.get(q(R,'embed'))
        if rid is None: continue
        tgt=[x for x in src.rels.getroot() if x.get('Id')==rid][0]
        rid_n[0]+=1; new='rF%d'%rid_n[0]
        n=copy.deepcopy(tgt); n.set('Id',new); dst.rels.getroot().append(n); bl.set(q(R,'embed'),new)
    return e
def timing(groups):
    groups=[g if isinstance(g,list) else [g] for g in groups]
    n=[2]
    def nid(): n[0]+=1; return n[0]
    def eff(sp,node):
        c,d,e=nid(),nid(),nid()
        return f'<p:par><p:cTn id="{c}" presetID="10" presetClass="entr" presetSubtype="0" fill="hold" nodeType="{node}"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst><p:set><p:cBhvr><p:cTn id="{d}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn><p:tgtEl><p:spTgt spid="{sp}"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set><p:animEffect transition="in" filter="fade"><p:cBhvr><p:cTn id="{e}" dur="500"/><p:tgtEl><p:spTgt spid="{sp}"/></p:tgtEl></p:cBhvr></p:animEffect></p:childTnLst></p:cTn></p:par>'
    pars=''
    for g in groups:
        a,b=nid(),nid()
        inner=''.join(eff(sp,'clickEffect' if i==0 else 'withEffect') for i,sp in enumerate(g))
        pars+=f'<p:par><p:cTn id="{a}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst><p:childTnLst><p:par><p:cTn id="{b}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>{inner}</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>'
    return etree.fromstring(f'<p:timing xmlns:p="{P}"><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst><p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>{pars}</p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq></p:childTnLst></p:cTn></p:par></p:tnLst></p:timing>')
def notes_of(sl):
    for r in sl.rels.getroot():
        if r.get('Type','').endswith('/notesSlide'):
            t=r.get('Target'); p=X+t if t.startswith('/') else os.path.normpath(os.path.join(X,os.path.dirname(sl.path),t))
            tr=etree.parse(p)
            for sp in tr.getroot().iter(q(P,'sp')):
                ph=sp.find('.//p:ph',ns)
                if ph is not None and ph.get('type')=='body': return p,tr,sp.find('p:txBody',ns)
    return None,None,None
def ptext(p): return ''.join(t.text or '' for t in p.iter(q(A,'t')))
HEAD=6
def note_triples(sl):
    p,tr,tb=notes_of(sl)
    if tb is None: return [],[]
    ps=[ptext(x) for x in tb.findall(q(A,'p'))]
    return ps[:HEAD],ps[HEAD:]
def set_notes(sl,lines):
    p,tr,tb=notes_of(sl)
    if tb is None: return
    old=tb.findall(q(A,'p'))
    for x in old: tb.remove(x)
    for ln in lines:
        e=etree.SubElement(tb,q(A,'p'),nsmap={'a':A}); r=etree.SubElement(e,q(A,'r')); t=etree.SubElement(r,q(A,'t')); t.text=ln
    tr.write(p,xml_declaration=True,encoding='UTF-8',standalone=True)

FORM={}; NUMB=set()
from PIL import Image
gen_n=[0]
def parity(it):
    num=[m for m in it['mem'] if nm(m).startswith('step_number')]
    if not num or not text(num[0]).isdigit(): return
    want=int(text(num[0]))%2==0; b=it['b']
    for c in b.iter(q(A,'srgbClr')):
        v=c.get('val').upper()
        if v in ('FFC247','8A1F2D'): c.set('val','FFC247' if want else '8A1F2D')
    for e in it['mem']:
        if not nm(e).startswith('formula'): continue
        bl=e.find('.//a:blip',ns); rid=bl.get(q(R,'embed')); sl=it['sl']
        tg=[x for x in sl.rels.getroot() if x.get('Id')==rid][0].get('Target')
        p=X+tg if tg.startswith('/') else os.path.normpath(os.path.join(X,os.path.dirname(sl.path),tg))
        im=Image.open(p).convert('RGBA'); px=im.load(); col=(255,194,71) if want else (255,255,255)
        for yy in range(im.height):
            for xx in range(im.width):
                r,g,bb,a=px[xx,yy]
                if a: px[xx,yy]=(col[0],col[1],col[2],a)
        gen_n[0]+=1; name=f'par_{gen_n[0]:04d}.png'; im.save(X+'/ppt/media/'+name)
        n=etree.SubElement(sl.rels.getroot(),'{http://schemas.openxmlformats.org/package/2006/relationships}Relationship'); n.set('Type','http://schemas.openxmlformats.org/officeDocument/2006/relationships/image'); n.set('Target','/ppt/media/'+name); n.set('Id',f'rPar{gen_n[0]}'); bl.set(q(R,'embed'),f'rPar{gen_n[0]}')
GAP=int(0.05*EMU); BOTTOM=int(5.34*EMU)
VER=sys.argv[3] if len(sys.argv)>3 else 'REV02'
SCALES=[float(v) for v in (sys.argv[2].split(',') if len(sys.argv)>2 else ['1.0'])]
report=[]; remove=[]
for (i,j) in groups:
    src=slides[i:j+1]
    raw=[]
    for sl in src:
        st,ex=steps_of(sl)
        hd,body=note_triples(sl); nst=len(st)
        for k,(b,mem) in enumerate(st):
            tt=b.find('.//p:cNvPr',ns).get('title'); nt=(tt.split('\u241f')+['']) if tt else body[3*k:3*k+3]
            raw.append(dict(sl=sl,b=b,mem=mem,ex=ex if k==len(st)-1 else [],note=nt,tail=body[3*nst:] if k==nst-1 else []))
    _ys=[box(it['b'])[1] for it in raw if box(it['b'])[1]<5*EMU]; top=min(_ys) if _ys else int(1.84*EMU)
    def plan(sc):
        chunks=[[]]; y=top
        for it in raw:
            H,_=card(it['b'],it['mem'],sc); it=dict(it,H=H)
            lim=BOTTOM
            if it['ex']: lim=min(box(e)[1] for e in it['ex'])-int(0.06*EMU)
            if chunks[-1] and y+H>lim: chunks.append([]); y=top
            chunks[-1].append(it); y+=H+GAP
            if it['ex']: chunks.append([]); y=top
        return [c for c in chunks if c]
    best=None
    for sc in SCALES:
        ch=plan(sc)
        if best is None or len(ch)<len(best[1]): best=(sc,ch)
    SC,chunks=best; items=[it for c in chunks for it in c]
    patched=any((it['b'].find('.//p:cNvPr',ns).get('descr') or '').startswith('ord:') for it in raw) or any(head(x).find('.//p:cNvPr',ns).get('descr')=='container' for x in src)
    if len(chunks)>len(src): raise SystemExit(f'FALTAN CONTENEDORES en «{base(src[0])}»: {len(chunks)} láminas necesarias, {len(src)} disponibles')
    if len(chunks)>=len(src) and not patched: report.append((base(src[0]),len(src),len(src),'sin cambio')); continue
    # desprender todo de sus láminas
    for it in items:
        for e in [it['b']]+it['mem']+it['ex']: e.getparent().remove(e)
    for ci,ch in enumerate(chunks):
        dst=src[ci]; y=top; spids=[]; NUMB.add(dst.path); FORM[dst.path]=[(it['note'][0],it['note'][1]) for it in ch if it['note']]
        if patched:
            for it in ch: parity(it)
        
        ids=[int(c.get('id')) for c in dst.sp.iter(q(P,'cNvPr'))]; nxt=[max(ids+[100])+1000]
        def newid():
            nxt[0]+=1; return nxt[0]
        tm=dst.root.find('p:timing',ns)
        if tm is not None: dst.root.remove(tm)
        anchor=[e for e in dst.shapes() if nm(e).startswith('credit')][0]
        for it in ch:
            b=it['b']; by=box(b)[1]; dy=y-by
            grp=etree.SubElement(dst.sp,q(P,'grpSp')); anchor.addprevious(grp)
            gid=newid()
            grp.append(etree.fromstring(f'<p:nvGrpSpPr xmlns:p="{P}"><p:cNvPr id="{gid}" name="paso_{text([m for m in it["mem"] if nm(m).startswith("step_number")][0])}"/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'))
            bx=box(b)
            grp.append(etree.fromstring(f'<p:grpSpPr xmlns:p="{P}" xmlns:a="{A}"><a:xfrm><a:off x="{bx[0]}" y="{y}"/><a:ext cx="{bx[2]}" cy="{it["H"]}"/><a:chOff x="{bx[0]}" y="{y}"/><a:chExt cx="{bx[2]}" cy="{it["H"]}"/></a:xfrm></p:grpSpPr>'))
            els=[b]+it['mem']
            for e in els:
                if e is not b:
                    cx0=box(e)[2]; scale_el(e,by,y,SC)
                    if nm(e).startswith('reason') and etree.QName(e).localname=='sp': setpos(e,cx=cx0,cy=textheight(e))
                else: setpos(b,y=y,cy=it['H'])
                move(e,it['sl'],dst); e.find('.//p:cNvPr',ns).set('id',str(newid())); grp.append(e)
            cur=[gid]; spids.append(cur); y+=it['H']+GAP
            for e in it['ex']:
                move(e,it['sl'],dst); e.find('.//p:cNvPr',ns).set('id',str(newid())); anchor.addprevious(e); cur.append(int(e.find('.//p:cNvPr',ns).get('id')))
        vf=[e for e in dst.shapes() if nm(e).startswith('visual_frame')]
        if vf and spids: spids[0].append(int(vf[0].find('.//p:cNvPr',ns).get('id')))
        hd,_=note_triples(dst); nl=list(hd)
        tails=[]
        for it in ch:
            nl+= (it['note'] if it['note'] else [])
            for t in it['tail']:
                if t and t not in tails: tails.append(t)
        set_notes(dst,nl+tails)

        # timing va después de clrMapOvr / transition
        t=timing(spids)
        ext=dst.root.find('p:extLst',ns)
        if ext is not None: ext.addprevious(t)
        else: dst.root.append(t)
        h=head(dst); ts=[x for x in h.iter(q(A,'t'))]
    for sl in src[len(chunks):]: remove.append(sl)
    report.append((base(src[0]),len(src),len(chunks),[len(c) for c in chunks],SC))

merged=set()
for (i,j) in groups:
    pass
def regroup(sl):
    st,ex=steps_of(sl)
    if not st: return
    ids=[int(c.get('id')) for c in sl.sp.iter(q(P,'cNvPr'))]; nxt=max(ids+[100])+2000; spids=[]
    anchor=[e for e in sl.shapes() if nm(e).startswith('credit')][0]
    for b,mem in st:
        bx=box(b); nxt+=1; gid=nxt
        grp=etree.Element(q(P,'grpSp')); b.addprevious(grp)
        num=[m for m in mem if nm(m).startswith('step_number')]
        grp.append(etree.fromstring(f'<p:nvGrpSpPr xmlns:p="{P}"><p:cNvPr id="{gid}" name="paso_{text(num[0]) if num else ""}"/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'))
        grp.append(etree.fromstring(f'<p:grpSpPr xmlns:p="{P}" xmlns:a="{A}"><a:xfrm><a:off x="{bx[0]}" y="{bx[1]}"/><a:ext cx="{bx[2]}" cy="{bx[3]}"/><a:chOff x="{bx[0]}" y="{bx[1]}"/><a:chExt cx="{bx[2]}" cy="{bx[3]}"/></a:xfrm></p:grpSpPr>'))
        for e in [b]+mem: grp.append(e)
        spids.append([gid])
    vf=[e for e in sl.shapes() if nm(e).startswith('visual_frame')]
    if vf: spids[0].append(int(vf[0].find('.//p:cNvPr',ns).get('id')))
    for e in ex: spids[-1].append(int(e.find('.//p:cNvPr',ns).get('id')))
    tm=sl.root.find('p:timing',ns)
    if tm is not None: sl.root.remove(tm)
    t=timing(spids); ext=sl.root.find('p:extLst',ns)
    if ext is not None: ext.addprevious(t)
    else: sl.root.append(t)

def compact_clicks(sl):
    tm=sl.root.find('p:timing',ns)
    if tm is None: return
    txt=etree.tostring(tm).decode()
    if txt.count('nodeType="clickEffect"')<=2: return
    if 'presetClass="exit"' in txt or 'presetClass="emph"' in txt or 'presetClass="path"' in txt or '<p:anim ' in txt: return
    order=[]
    for x in re.findall(r'spid="(\d+)"',txt):
        if x not in order: order.append(x)
    byid={}
    for e in sl.sp.iter(q(P,'sp'),q(P,'pic'),q(P,'grpSp'),q(P,'cxnSp'),q(P,'graphicFrame')):
        c=e.find('.//p:cNvPr',ns)
        if c is not None: byid[c.get('id')]=e
    bands=[e for e in sl.shapes() if nm(e).startswith(('step_band','focus_band'))]
    def unit(x):
        e=byid.get(x)
        if e is None: return ('x',x)
        n=nm(e)
        if n.startswith(FIG): return ('fig',)
        try: bx=box(e)
        except Exception: return ('x',x)
        cy=bx[1]+bx[3]/2
        for b in bands:
            bb=box(b)
            if bb[1]-1000<=cy<=bb[1]+bb[3]+1000 and n.startswith(('step','focus','formula','reason')): return ('band',nm(b))
        return ('x',x)
    groups=[];last=None
    for x in order:
        u=unit(x)
        if groups and u==last and u[0]!='x': groups[-1].append(int(x))
        else: groups.append([int(x)])
        last=u
    if len(groups)>=txt.count('nodeType="clickEffect"'): return
    sl.root.remove(tm); t=timing(groups); ext=sl.root.find('p:extLst',ns)
    if ext is not None: ext.addprevious(t)
    else: sl.root.append(t)
for sl in remove: sldIdLst.remove(sl.el)
for sl in slides:
    if sl in remove: continue
    if kind(sl)=='pasos' and not any(etree.QName(e).localname=='grpSp' and nm(e).startswith('paso_') for e in sl.shapes()): regroup(sl)
    elif not any(etree.QName(e).localname=='grpSp' and nm(e).startswith('paso_') for e in sl.shapes()): compact_clicks(sl)
keep=[s for s in slides if s not in remove]; n=len(keep)
# renumerar «Título · k» por título base
from collections import defaultdict
cnt=defaultdict(list)
for sl in keep:
    h=head(sl)
    if h is not None and (re.search(r'\s·\s\d+$',text(h)) or sl.path in NUMB): cnt[base(sl)].append(sl)
for b,ls in cnt.items():
    for k,sl in enumerate(ls,1):
        ts=[x for x in head(sl).iter(q(A,'t'))]
        ts[0].text=b+(f' · {k}' if len(ls)>1 else '')
        for x in ts[1:]: x.text=''
for k,sl in enumerate(keep,1):
    for e in sl.shapes():
        if nm(e).startswith('status'):
            for t in e.iter(q(A,'t')):
                if t.text: t.text=re.sub(r'REV\d+',VER,re.sub(r'\d+/\d+$',f'{k}/{n}',t.text))
    sl.tree.write(X+'/'+sl.path,xml_declaration=True,encoding='UTF-8',standalone=True)
    sl.rels.write(sl.relp,xml_declaration=True,encoding='UTF-8',standalone=True)
for k,sl in enumerate(keep,1):
    for e in sl.sp.iter(q(P,'sp'),q(P,'pic')):
        try:
            if box(e)[1]>5.7*EMU: print('FUERA DE LÁMINA:',k,base(sl),nm(e)); break
        except Exception: pass
pres.write(X+'/ppt/presentation.xml',xml_declaration=True,encoding='UTF-8',standalone=True)
json.dump(report,open('report.json','w'),ensure_ascii=False,indent=1)
json.dump(FORM,open('formulas.json','w'),ensure_ascii=False,indent=1)
print(len(slides),'->',n); 
for r in report: print(r)
