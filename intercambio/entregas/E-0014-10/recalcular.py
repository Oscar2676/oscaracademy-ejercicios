"""Recálculo de90 JPG. Python3+SymPy; solo escribe cuentas.json.
Pruebas simbólicas universales; controles adicionales rotulados, no prueba por muestreo.
"""
from pathlib import Path
import sympy as s
import json
n,k=s.symbols('n k',integer=True,positive=True)
a,d=s.symbols('a d',real=True)
rows=[]
def ck(lam,title,L,R,kind='cuenta'):
 ok=L==R or s.simplify(L-R)==0
 rows.append(dict(lamina=lam,tipo=kind,cuenta=title,obtenido=str(L),esperado=str(R),coincide=bool(ok)))
def chain(lam,title,V):
 for j in range(len(V)-1):ck(lam,title+f' paso{j+1}',V[j],V[j+1],'identidad')
A=a+(n-1)*d
for i,val in enumerate([5,8,11,14],1):ck('4–15','a'+str(i),A.subs({a:5,d:3,n:i}),val)
for i,j in [(5,8),(8,11),(11,14)]:ck('5–6','Diferencia '+str(j)+'−'+str(i),s.Integer(j)-i,3)
for num,prev,res in [(2,5,8),(3,8,11),(4,11,14)]:chain('8–12','Recurrencia índice'+str(num),[s.Integer(prev)+3,s.Integer(res)])
chain('13–14','Dos aumentos',[s.Integer(5)+3+3,s.Integer(5)+2*3,s.Integer(11)])
ck(14,'Tres aumentos',s.Integer(5)+3*3,14)
ck(15,'Fórmula con d3',A.subs({a:5,d:3}),5+(n-1)*3,'identidad universal')
ck(16,'Diferencia general',A.subs(n,n+1)-A,d,'identidad universal')
chain('18–19','Inducción base',[a+(s.Integer(1)-1)*d,a+0*d,a+0,a])
chain('20–22','Inducción paso',[a+(k-1)*d+d,a+((k-1)+1)*d,a+k*d,a+((k+1)-1)*d])
ck(22,'Recurrencia simbólica satisfecha',A.subs(n,k+1),A.subs(n,k)+d,'identidad universal')
for i,prod,total in [(2,3,8),(3,6,11),(4,9,14)]:
 chain('23–28','Fórmula n='+str(i),[s.Integer(5)+(i-1)*3,s.Integer(5)+prod,s.Integer(total)])
for aa,dd,vals,lams in [(12,-2,[12,10,8,6],'29–33'),(7,0,[7,7,7,7],'71–75'),(3,2,[3,5,7,9,11],'76 adicional')]:
 prev=s.Integer(aa)
 for i,val in enumerate(vals,1):
  ck(lams,'Explícita n'+str(i),A.subs({a:aa,d:dd,n:i}),val,'dato/figura')
  if i>1:chain(lams,'Recurrencia n'+str(i),[prev+dd,s.Integer(val)])
  prev=s.Integer(val)
ck(34,'Distancia entre índices',s.Integer(5)-2,3)
ck('35–39','Diferencia hallada',s.solve(s.Eq(16,7+3*d),d)[0],3,'solución exacta')
chain('35–37','Residuos restar7',[16-(7+3*d),(16-7)-(7+3*d-7),(16-7)-3*d,9-3*d])
ck(37,'Dividir3',(9-3*d)/3,s.Integer(9)/3-3*d/3,'ecuación equivalente')
ck(38,'Cancelar3',3*d/3,d,'identidad')
ck(38,'Cociente9/3',s.Integer(9)/3,3)
ck('40–42','Inicial obtenido',s.solve(s.Eq(7,a+3),a)[0],4,'solución exacta')
chain('41–42','Restar3',[7-(a+3),(7-3)-(a+3-3),(7-3)-a,4-a])
B=4+(n-1)*3
for i,val in [(1,4),(2,7),(5,16)]:ck('43 adicional','Reconstrucción a'+str(i),B.subs(n,i),val,'comprobación adicional')
# Contraejemplo a continuación única: mismo prefijo, diferente cuarto.
for i in [1,2,3]:ck('44 adicional','Prefijo n'+str(i),(2*n+(n-1)*(n-2)*(n-3)).subs(n,i),2*i,'contraejemplo adicional')
ck('44 adicional','Cuarto alternativo',(2*n+(n-1)*(n-2)*(n-3)).subs(n,4),14,'contraejemplo adicional; no fórmula del original')
terms=[5,8,11,14]
for j,total in enumerate([5,13,24,38],1):ck('45–50','S'+str(j),sum(terms[:j]),total,'suma exacta')
chain('45–50','S2',[s.Integer(5)+8,s.Integer(13)])
chain('45–50','S3',[s.Integer(13)+11,s.Integer(24)])
chain('45–50','S4',[s.Integer(24)+14,s.Integer(38)])
ck(51,'Sumatoria4',s.summation(5+(k-1)*3,(k,1,4)),38,'sumatoria exacta')
for j in [1,2,3]:ck('52–53','Caso cortoS'+str(j),s.summation(a+(k-1)*d,(k,1,j)),sum(a+(i-1)*d for i in range(1,j+1)),'identidad')
chain('54–58','Dos copias de S4',[2*sum(terms),(5+14)+(8+11)+(11+8)+(14+5),s.Integer(19)+(8+11)+(11+8)+(14+5),s.Integer(19)+19+(11+8)+(14+5),s.Integer(19)+19+19+(14+5),s.Integer(19)+19+19+19,s.Integer(4)*19,s.Integer(76)])
ck(58,'Dividir2',s.Rational(76,2),38)
Ak=a+(k-1)*d;Ank=a+((n+1-k)-1)*d
chain('60–63','Pareja general',[Ak+Ank,a+(k-1)*d+a+(n-k)*d,2*a+((k-1)+(n-k))*d,2*a+(n-1)*d,a+(a+(n-1)*d),a+A])
S=s.summation(a+(k-1)*d,(k,1,n));Rev=s.summation(a+(n-k)*d,(k,1,n))
ck(64,'Orden inverso misma suma',S,Rev,'identidad universal')
chain('65–67','Emparejar sumas',[S+Rev,s.summation((a+(k-1)*d)+(a+(n-k)*d),(k,1,n)),s.summation(a+A,(k,1,n)),n*(a+A)])
ck(68,'Fórmula suma general',S,n*(a+A)/2,'identidad universal')
for j in [1,2,3]:ck('68 adicional','Fórmula caso n'+str(j),S.subs(n,j),j*(a+A.subs(n,j))/2,'borde exacto')
chain('69–70','Comprobar S4',[s.Integer(4)*(5+14)/2,s.Integer(4)*19/2,s.Rational(76,2),s.Integer(38)])
for aa,dd in [(5,3),(12,-2),(7,0),(-2,-3),(s.Rational(1,2),s.Rational(2,3))]:
 for j in [1,2,5]:ck('68 adicional','Suma a='+str(aa)+' d='+str(dd)+' n='+str(j),sum(aa+(i-1)*dd for i in range(1,j+1)),(n*(a+A)/2).subs({a:aa,d:dd,n:j}),'ejemplo adicional; no prueba universal')
chain('77–79','EjercicioA',[A.subs({a:4,d:2,n:6}),s.Integer(4)+(6-1)*2,s.Integer(4)+5*2,s.Integer(4)+10,s.Integer(14)])
F=3+(n-1)*4
chain('80–81','Restar3',[23-F,(23-3)-(3+(n-1)*4-3),(23-3)-(n-1)*4,20-(n-1)*4])
ck(82,'Dividir4',(20-(n-1)*4)/4,s.Integer(20)/4-(n-1)*4/4,'ecuación equivalente')
ck(82,'Cancelar4',(n-1)*4/4,n-1,'identidad')
ck(83,'Cociente20/4',s.Integer(20)/4,5)
chain('83–84','Sumar1',[5-(n-1),(5+1)-(n-1+1),(5+1)-n,6-n])
ck(85,'Índice exacto',s.solve(s.Eq(F,23),n)[0],6,'solución natural')
ck('85 adicional','Comprobar término23',F.subs(n,6),23,'sustitución adicional')
chain('86–88','Auditorio',[A.subs({a:12,d:2,n:8}),s.Integer(12)+(8-1)*2,s.Integer(12)+7*2,s.Integer(12)+14,s.Integer(26)])
ck('88 adicional','Fila8 en dominio',s.FiniteSet(*range(1,11)).contains(8),s.S.true,'dominio finito')
for i in range(1,11):ck('88 adicional','Asientos fila'+str(i),12+(i-1)*2,10+2*i,'control adicional del modelo finito')
assert all(r['coincide'] for r in rows),[r for r in rows if not r['coincide']]
obj=dict(pieza='E-0014-10',laminas_leidas=90,comprobaciones=len(rows),coinciden=len(rows),discrepancias=0,detalle=rows,nota='Identidades generales bajo índices positivos. Ejemplos adicionales no son prueba universal. No certifica movimiento ni cada píxel de figuras.')
Path(__file__).with_name('cuentas.json').write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
print(len(rows))
