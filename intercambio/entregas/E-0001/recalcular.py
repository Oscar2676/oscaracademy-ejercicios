"""Revisión independiente P-0001. No modifica la hoja; usa SymPy exacto.
Ejecutar desde cualquier carpeta: python recalcular.py
"""
import hashlib
import itertools
import json
from pathlib import Path
import sympy as s

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
PAGE = ROOT / 'determinantes/lote28/H09_resolucion_de_sistemas_de_ecuaciones_lineales_por_determinantes.html'
rows = []
def system(name, a,b,c,d,e,f, expected):
    A=s.Matrix([[a,b],[c,d]]); B=s.Matrix([e,f])
    ds=[A.det(),s.Matrix([[e,b],[f,d]]).det(),s.Matrix([[a,e],[c,f]]).det()]
    assert ds==list(expected), (name,ds,expected)
    item={'ubicacion':name,'Delta':str(ds[0]),'Delta_x':str(ds[1]),'Delta_y':str(ds[2]),'coincide':True}
    if ds[0]:
        sol=s.Matrix([ds[1]/ds[0],ds[2]/ds[0]])
        assert A*sol==B
        item['solucion']=[str(v) for v in sol]
    else:
        item['tipo']='infinitas' if A.rank()==A.row_join(B).rank() else 'ninguna'
    rows.append(item)

system('Encabezado 1',1,2,3,-1,4,5,(-7,-14,-7))
system('Encabezado 2 / animación paso 3',1,2,2,4,4,6,(0,4,-2))
system('Encabezado 3 / animación pasos 4–5',1,2,2,4,4,8,(0,0,0))
system('Ejemplo 1',3,-1,1,2,5,4,(7,14,7))
system('Ejemplo 2',2,-3,-4,6,1,5,(0,21,14))
system('Ejemplo 3',2,-3,-4,6,1,-2,(0,0,0))
system('Ejemplo 4: k=2',1,2,2,4,1,2,(0,0,0))
system('Ejemplo 4: k=-2',1,-2,-2,4,1,2,(0,8,4))
system('Ejercicio A',6,4,9,6,10,15,(0,0,0))
system('Ejercicio B: m=4',2,4,4,8,4,8,(0,0,0))
system('Ejercicio B: m=-4',2,-4,-4,8,4,8,(0,64,32))
system('Ejercicio C: boleta 13800',2,3,4,6,6900,13800,(0,0,0))
system('Ejercicio C: boleta 14000',2,3,4,6,6900,14000,(0,-600,400))
system('Animación: estado inicial',1,2,2,6,4,10,(2,4,2))
system('Animación: m=4, f=10',1,2,2,4,4,10,(0,-4,2))

a,b,c,d,e,f,x,y,t,k,m=s.symbols('a b c d e f x y t k m', real=True)
def ident(lhs,rhs): assert s.simplify(lhs-rhs)==0, (lhs,rhs)
# Cada producto y cancelación de las demostraciones, sin aproximación.
ident(d*(a*x+b*y)-b*(c*x+d*y),(a*d-b*c)*x)
ident(d*e-b*f,e*d-b*f)
ident(a*(c*x+d*y)-c*(a*x+b*y),(a*d-b*c)*y)
ident(a*f-c*e,a*f-e*c)
ident((c/a)*(a*x+b*y),c*x+(b*c/a)*y) # a != 0
ident(a*((e-b*t)/a)+b*t,e)
ident((c*x+d*y-f).subs({d:b*c/a,f:e*c/a,x:(e-b*t)/a,y:t}),0)
for value, expected in [(0,4),(1,2),(2,0)]: ident(4-2*value,expected)
ident(-2*(2*x-3*y),-4*x+6*y); ident(-2*1,-2)
ident(2*((1+3*t)/2)-3*t,1); ident(-4*((1+3*t)/2)+6*t,-2)
ident(6*((5-2*t)/3)+4*t,10); ident(9*((5-2*t)/3)+6*t,15)
ident(4-k*k,(2-k)*(2+k)); ident(4-2*k,2*(2-k))
ident((4-2*k)/(4-k*k),2/(2+k)); ident((2-k)/(4-k*k),1/(2+k))
ident(2/(2+k)+k/(2+k),1); ident(k*2/(2+k)+4/(2+k),2) # k != ±2
ident(16-m*m,(4-m)*(4+m)); ident(32-8*m,8*(4-m)); ident(16-4*m,4*(4-m))
ident((32-8*m)/(16-m*m),8/(4+m)); ident((16-4*m)/(16-m*m),4/(4+m))
ident(2*8/(4+m)+m*4/(4+m),4); ident(m*8/(4+m)+8*4/(4+m),8) # m != ±4
for coffee,pastry in [(1500,1300),(1800,1100)]:
    assert 2*coffee+3*pastry==6900 and 4*coffee+6*pastry==13800
assert 2*6900==13800
assert len([(3450-3*j,2*j) for j in range(1,1150) if 3450-3*j>0])==1149
A=s.ones(3); B=s.Matrix([1,2,3]); dets=[A.det()]
for j in range(3):
    M=A.copy(); M[:,j]=B; dets.append(M.det())
assert dets==[0,0,0,0] and A.rank()==1 and A.row_join(B).rank()==2

# Verificación de la clasificación 2x2 contra reducción de filas exacta.
count=0
for vals in itertools.product((-1,0,1),repeat=6):
    aa,bb,cc,dd,ee,ff=vals
    A=s.Matrix([[aa,bb],[cc,dd]]); B=s.Matrix([ee,ff])
    D=aa*dd-bb*cc; DX=ee*dd-bb*ff; DY=aa*ff-ee*cc
    predicted='unica' if D else ('ninguna' if DX or DY else ('infinitas' if any(vals[:4]) or not(ee or ff) else 'ninguna'))
    actual='ninguna' if A.rank()!=A.row_join(B).rank() else ('unica' if A.rank()==2 else 'infinitas')
    assert predicted==actual,(vals,predicted,actual)
    count+=1

result={'hoja_sha256':hashlib.sha256(PAGE.read_bytes()).hexdigest(),
        'cuentas_estaticas':rows,'identidades_simbolicas':'todas coinciden',
        'contraejemplo_3x3':{'determinantes':list(map(int,dets)),'rango_A':1,'rango_ampliada':2},
        'clasificaciones_exactas_verificadas':count,'precios_enteros_positivos':1149}
(OUT/'cuentas.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print('Cuentas e identidades correctas; 729 sistemas contrastados con rangos exactos.')
