#!/bin/bash
# uso: pack.sh <dir> <salida> ; empaqueta w/, valida, PDF y hoja de contacto de láminas tocadas
S=/root/.claude/skills/synced/18ee1d86-8caa-4f95-b902-97c73e67be60_17eede12-ea23-4920-bc7d-8751b47a0916/pptx/scripts
cd /home/claude/repaso/$1 && python3 $S/clean.py w >/dev/null; (cd w && rm -f ../$2.pptx && zip -qXrD ../$2.pptx .) && python3 $S/office/validate.py $2.pptx --original orig.pptx | tail -1; timeout 500 python3 $S/office/soffice.py --headless --convert-to pdf $2.pptx >/dev/null 2>&1; pdfinfo $2.pdf | grep Pages
python3 -I - $2 <<'PY'
import re,os,subprocess,glob,sys
from PIL import Image
out=sys.argv[1]; d='w'; pres=open(d+'/ppt/presentation.xml',encoding='utf8').read(); rels=open(d+'/ppt/_rels/presentation.xml.rels',encoding='utf8').read()
rm={}
for m in re.finditer(r'<Relationship [^>]*>',rels):
    t=m.group(0); tg=re.search(r'Target="([^"]+)"',t).group(1); rm[re.search(r'Id="([^"]+)"',t).group(1)]=tg.lstrip('/') if tg.startswith('/') else 'ppt/'+tg
ids=re.findall(r'<p:sldId [^>]*r:id="([^"]+)"',pres); hit=[]
for k,i in enumerate(ids,1):
    p=rm[i]; rel=open(d+'/ppt/slides/_rels/'+p.split('/')[-1]+'.rels',encoding='utf8').read()
    if 'gen_' in rel or 'par_' in rel: hit.append(k)
print(len(hit),hit)
for f in glob.glob('h-*.jpg')+glob.glob('hs*.jpg'): os.remove(f)
for k in hit: subprocess.run(['pdftoppm','-jpeg','-r','48','-f',str(k),'-l',str(k),out+'.pdf','h'])
fs=sorted(glob.glob('h-*.jpg')); ims=[Image.open(f) for f in fs]; w,h=ims[0].size; per=20
for a in range(0,len(ims),per):
    M=Image.new('RGB',(w*4,h*5),'white')
    for i,im in enumerate(ims[a:a+per]): M.paste(im,((i%4)*w,(i//4)*h))
    M.save('hs%d.jpg'%(a//per),quality=82)
PY
