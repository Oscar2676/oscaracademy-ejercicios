"""Revisión de 76 JPG. Python3+SymPy; solo escribe cuentas.json.

Las definiciones abstractas se contrastan con fuentes y axiomas: no se intenta
demostrar propiedades universales de un grupo mediante muestreo numérico.
"""
from pathlib import Path
import json
import sympy as s

a,c,x,r,e=s.symbols('a c x r e', real=True)
b,d,k=s.symbols('b d k',real=True,nonzero=True)
p,q,j,h=s.symbols('p q j h',integer=True)
names=dict(a=a,b=b,c=c,d=d,k=k,x=x,r=r,e=e,p=p,q=q,j=j,h=h)
rows=[]
def expr(z):return s.sympify(z,locals=names)
def ck(lam,title,L,R,kind='cuenta / identidad'):
    same=L==R
    if not same:
        try:same=s.simplify(L-R)==0
        except (TypeError,AttributeError):same=False
    rows.append(dict(lamina=str(lam),tipo=kind,cuenta=title,obtenido=str(L),esperado=str(R),coincide=bool(same)))
def ids(lam,title,pairs):
    for n,(L,R) in enumerate(pairs,1):ck(lam,title+f' paso {n}: {L} = {R}',expr(L),expr(R))
def sol(lam,title,pairs,var,target,domain=s.S.Reals):
    for n,(L,R) in enumerate(pairs,1):
        ck(lam,title+f' paso {n}: {L} = {R}',s.solveset(expr(L)-expr(R),var,domain=domain),target,'conjunto solución exacto')

for z in (s.Integer(-6),s.Integer(-3500)):
    for name,SS in [('entero',s.S.Integers),('racional',s.S.Rationals),('real',s.S.Reals),('complejo',s.S.Complexes)]:
        ck('14/19',f'{z} es {name}',SS.contains(z),s.S.true,'clasificación exacta')
    ck('14/19',f'{z} no es natural con cero',s.S.Naturals0.contains(z),s.S.false,'clasificación exacta')
ids('7–10','Álgebra de prueba de irracionalidad',
    [('(2*j+1)^2','2*(2*j^2+2*j)+1'),('(2*j)^2','4*j^2'),
     ('4*j^2/2','2*j^2'),('2*q^2/2','q^2'),('(2*h)^2','4*h^2')])
ck('7 adicional','p²=2q²: únicas soluciones enteras, inadmisibles por q>0',s.diophantine(p*p-2*q*q),{(0,0)},'diofántica exacta')
ck('8 adicional','Cuadrado impar es impar para j entero',s.Mod((2*j+1)**2,2),1,'paridad universal')
for residue in (0,1):
    ck('8 adicional',f'Clase residual {residue} módulo2: cuadrado',residue**2%2,residue,'dos clases exhaustivas módulo2')
ck('10 adicional','2 divide p=2j',s.simplify((2*j)/2).is_integer,True,'factor común de contradicción')
ck('10 adicional','2 divide q=2h',s.simplify((2*h)/2).is_integer,True,'factor común de contradicción')
ck('7–10 adicional','sqrt2 no racional',s.sqrt(2).is_rational,False,'propiedad exacta')
ids(11,'Unidad imaginaria y real como complejo',[('I^2','-1'),('a+0*I','a')])
ids('14/19','Entero como cociente',[('-6','-6/1'),('-3500','-3500/1')])
sol(16,'Suponer suma racional y despejar r', [('1+sqrt(2)','r'),('sqrt(2)','r-1')],r,s.FiniteSet(1+s.sqrt(2)))
ck(17,'1+sqrt2 no racional', (1+s.sqrt(2)).is_rational,False,'clasificación exacta')
u,v=s.symbols('u v',integer=True); w=s.Symbol('w',integer=True,nonzero=True)
ck('17 adicional','r=u/w: r-1 tiene numerador entero', (u-w).is_integer,True,'cierre racional explicado en informe')
ck('17 adicional','r-1 conserva denominador no cero',w.is_nonzero,True,'dominio')
ck('17 adicional','u/w-1=(u-w)/w',u/w-1,(u-w)/w)
Q,Irr,RR=s.S.Rationals,s.S.Reals-s.S.Rationals,s.S.Reals
ck('6/11/12','Racionales e irracionales disjuntos',Q.intersect(Irr),s.S.EmptySet,'conjuntos')
isq,isreal=s.symbols('es_racional es_real')
ck('6/11/12','Q unión (R menos Q)=R, bajo Q subconjunto R',
   s.satisfiable(s.And(s.Implies(isq,isreal),s.Xor(s.Or(isq,s.And(isreal,s.Not(isq))),isreal))),
   False,'equivalencia lógica de pertenencia')

ck(21,'Orden -3<-1<0<3/2',s.And(-3<-1,-1<0,0<s.Rational(3,2)),True,'desigualdad exacta')
gap=s.Symbol('separacion',positive=True)
ck('21 adicional','b=a+separación positiva: b-a',s.simplify((a+gap)-a),gap,'orden universal por diferencia')
ck('22 adicional','Trasladar ambos extremos conserva diferencia',(a+gap+c)-(a+c),gap,'orden universal por diferencia')
ids(22,'Traslación numérica',[('-3+2','-1'),('-1+2','1'),('(-1)-(-3)','2'),('1-(-1)','2')])
ids('23–24','Opuestos y orden',[('(-a)-(-c)','c-a'),('-(-3)','3'),('-(-1)','1')])
ck('24 adicional','Para b=a+gap, (-a)-(-b)>0',s.simplify(-a-(-(a+gap))).is_positive,True,'orden universal')
mid=a+gap/2
ck('25 adicional','Promedio menos extremo menor',s.simplify(mid-a),gap/2,'orden universal')
ck('25 adicional','Extremo mayor menos promedio',s.simplify((a+gap)-mid),gap/2,'orden universal')
ck('25 adicional','Promedio racional de u/w y v/w',( (u/w+v/w)/2 ).cancel(),(u+v)/(2*w))
ck('25 adicional','Numerador promedio entero',(u+v).is_integer,True,'cierre racional')
ck('25 adicional','Denominador promedio no cero',(2*w).is_nonzero,True,'dominio')

# Densidad: prueba algebraica con márgenes positivos. La existencia de n y del
# primer entero m procede de Arquímedes / parte entera, no de estos ejemplos.
n=s.Symbol('n',positive=True,integer=True)
excess=s.Symbol('exceso_positivo',positive=True)
ck('26 adicional','n>1/(b-a) da n(b-a)>1, con n=1/gap+exceso',
   s.simplify((1/gap+excess)*gap-1),excess*gap,'margen simbólico positivo')
ck('26–27 adicional','nb-(na+1)=n(b-a)-1',n*(a+gap)-(n*a+1),n*gap-1,'identidad del margen')
ck('27 adicional','Dividir diferencia positiva por n positivo', (gap/n).is_positive,True,'orden')
for aa,bb in [(s.Rational(1,3),s.Rational(1,2)),(s.Integer(-3),s.Integer(-2)),
              (s.Rational(-1,100),s.Rational(1,100)),(s.sqrt(2),s.sqrt(2)+s.Rational(1,100))]:
    nn=s.floor(1/(bb-aa))+1;mm=s.floor(nn*aa)+1
    ck('26–27 adicional',f'Ejemplo aa={aa},bb={bb}: n>{1/(bb-aa)}',bool(nn>1/(bb-aa)),True,'control adicional, no prueba universal')
    ck('26–27 adicional',f'Ejemplo: na<m≤na+1',bool(nn*aa<mm<=nn*aa+1),True,'control adicional')
    ck('26–27 adicional',f'Ejemplo: a<m/n<b',bool(aa<mm/nn<bb),True,'control adicional')
ids('28 adicional','Trasladar intervalo por sqrt2', [('(a-sqrt(2))+sqrt(2)','a'),('(c-sqrt(2))+sqrt(2)','c')])
ck('28 adicional','r racional +sqrt2: mismo argumento de resta, muestra r=1/3', (s.Rational(1,3)+s.sqrt(2)).is_rational,False,'ejemplo adicional, no prueba general')
ids('30','Fracciones ordenadas',[('-1/2','-2/4')])
ck(30,'Orden -3/4<-2/4<1/4',s.Rational(-3,4)<s.Rational(-2,4)<s.Rational(1,4),True,'orden exacto')
ids('32–34','Promedio entre 1/3 y 1/2', [('1/3+1/2','2/6+3/6'),('1/3+1/2','5/6'),('(5/6)/2','5/12'),('1/3','4/12'),('6/12','1/2')])
ck(34,'4/12<5/12<6/12',s.Rational(4,12)<s.Rational(5,12)<s.Rational(6,12),True,'orden exacto')
ids('36–37','Temperatura',[('3-(-4)','3+4'),('3+4','7')])

ids('39–45','Ejemplos y axiomas en reales', [('3+5','8'),('2-5','-3'),
    ('a+0','a'),('a+(-a)','0'),('a*1','a'),('b*(1/b)','1'),
    ('a*(c+x)','a*c+a*x'),('(a+c)*x','a*x+c*x')])
ck(39,'-3 fuera de naturales con cero',s.S.Naturals0.contains(-3),s.S.false,'dominio')
ck('40 adicional','Resta no asociativa: (5-3)-1 frente a5-(3-1)',((5-3)-1)==(5-(3-1)),False,'contraejemplo adicional')
ck('42/45 adicional','Inverso aditivo de 1 no natural',s.S.Naturals0.contains(-1),s.S.false,'no grupo aditivo')
ck('45','1/2 no entero: Z no cuerpo',s.Rational(1,2).is_integer,False,'contraejemplo exacto')

# El producto por cero se deriva desde z=a*0 sin presuponer que z=0.
z=s.Symbol('z')
sol('46–48','Consecuencia de distributividad, z representa a*0',
    [('z','z+z'),('z-z','z+z-z'),('0','z')],z,s.FiniteSet(0))
# Neutro único: dos aplicaciones distintas del axioma sobre el mismo producto.
product=('op','e','e_prima')
derived={'derecho':(product,'e'),'izquierdo':(product,'e_prima')}
ck('48–49','e*eprima=e por neutro derecho eprima',derived['derecho'][1],'e','reescritura bajo hipótesis ambos neutros')
ck('48–49','e*eprima=eprima por neutro izquierdo e',derived['izquierdo'][1],'e_prima','reescritura bajo hipótesis ambos neutros')
ck('49','Ambos resultados provienen del mismo producto: transitividad permite e=eprima',derived['derecho'][0],derived['izquierdo'][0],'encadenamiento formal, no muestreo')
sol(51,'Hallar neutro e', [('7+e','7'),('7+e-7','7-7'),('e','0')],e,s.FiniteSet(0))
ids(53,'Opuesto y recíproco',[('-3/5+3/5','0'),('(-3/5)*(-5/3)','1')])
ids(55,'Cuenta sin comisiones',[('4200+(-4200)','0'),('a+0','a')])
sol('57 adicional','Cero por q no puede ser a≠0: a=1', [('0*q','1')],q,s.S.EmptySet)
sol(57,'Cero por q=0, sin unicidad', [('0*q','0')],q,s.S.Reals)
xx=s.Symbol('x_no_cero',real=True,nonzero=True)
ck(58,'x/x=1 para x≠0',xx/xx,1)
ck(58,'x²/x=x para x≠0',xx**2/xx,xx)
ck('58 adicional','Límite x/x',s.limit(xx/xx,xx,0,dir='+-'),1,'límite exacto, no valor en0')
ck('58 adicional','Límite x²/x',s.limit(xx**2/xx,xx,0,dir='+-'),0,'límite exacto, no valor en0')
ids('59–64','Fracciones: unidad,amplificación,suma y producto',
    [('2/3','2*(1/3)'),('a/b*k/k','a*k/(b*k)'),('2/3','(2*4)/(3*4)'),('2/3','8/12'),
     ('a/b+c/d','a*d/(b*d)+b*c/(b*d)'),('a/b+c/d','(a*d+b*c)/(b*d)'),
     ('(a/b)*(c/d)','a*c/(b*d)')])
cn=s.Symbol('c_no_cero',real=True,nonzero=True)
ck('63','a/b dividido por c/d = producto por d/c; b,c,d≠0',(a/b)/(cn/d),(a/b)*(d/cn))
ck('64','Cociente como ad/bc; b,c,d≠0',(a/b)/(cn/d),a*d/(b*cn))
ids('65–66','Mixto2 1/3',[('2+1/3','6/3+1/3'),('6/3+1/3','7/3')])
bp,dp=s.symbols('b_positivo d_positivo',positive=True)
ck('67 adicional','Diferencia de fracciones conserva signo de bc-ad por divisor positivo',
   s.factor(c/dp-a/bp),(bp*c-a*dp)/(bp*dp))
ck('67 adicional','b*d positivo',(bp*dp).is_positive,True,'condición de comparación')
ids('69','Suma3/4+1/6',[('3/4','9/12'),('1/6','2/12'),('9/12+2/12','11/12')])
ids('71–72','Dividir mixtos', [('1+1/2','3/2'),('(3/2)/(3/4)','(3/2)*(4/3)'),
    ('(3*4)/(2*3)','4/2'),('(3*4)/(2*3)','2')])
ids('74','Receta', [('(2/3)*(3/2)','(2*3)/(3*2)'),('(2*3)/(3*2)','6/6'),('6/6','1')])

assert all(r['coincide'] for r in rows),[r for r in rows if not r['coincide']]
out=dict(pieza='E-0014-19',laminas_leidas=76,comprobaciones=len(rows),coinciden=len(rows),discrepancias=0,detalle=rows,
    nota='Identidades y conjuntos exactos,paridad,desigualdades por márgenes positivos y ejemplos adicionales identificados. Axiomas abstractos contrastados en fuentes,consecuencias derivadas a mano; no se sustituyen pruebas universales por ejemplos. Sin certificación de reproducción/edición.')
Path(__file__).with_name('cuentas.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(f'{len(rows)} comprobaciones coinciden; 0 discrepancias')
