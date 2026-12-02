import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import rcParams
import io
from PIL import Image
WHITE='#FFFFFF'; GOLD=None; REASON=(184/255,154/255,162/255)
def _draw(s,color,fs,dpi,fontset,family=None):
    rcParams['mathtext.fontset']=fontset
    fig=plt.figure(figsize=(0.01,0.01),dpi=dpi)
    kw=dict(color=color,fontsize=fs)
    if family: kw['family']=family
    fig.text(0,0,s,**kw)
    b=io.BytesIO(); fig.savefig(b,format='png',dpi=dpi,transparent=True,bbox_inches='tight',pad_inches=0.0); plt.close(fig)
    b.seek(0); im=Image.open(b).convert('RGBA'); bb=im.getbbox()
    return im.crop(bb) if bb else im
import re
def norm(t):
    t=re.sub(r'\\ge(?![a-zA-Z])',r'\\geq ',t); t=re.sub(r'\\le(?![a-zA-Z])',r'\\leq ',t); t=re.sub(r'\\ne(?![a-zA-Z])',r'\\neq ',t)
    return t
def formula(latex,color=WHITE,fs=28.0,dpi=128): return _draw('$'+norm(latex)+'$',color,fs,dpi,'stix')
def reason(text,fs=11.3,dpi=192): return _draw(norm(text),REASON,fs,dpi,'cm','Liberation Sans')
if __name__=='__main__':
    for fs in (26,27,28,29,30):
        im=formula(r'u^2=k,\quad k>0',fs=fs); print('f',fs,im.size)
    for fs in (11,11.5,12,12.5):
        im=reason(r'Sea $s=\sqrt{k}>0$. Demostraremos las posibilidades usando el producto nulo.',fs=fs); print('r',fs,im.size)
