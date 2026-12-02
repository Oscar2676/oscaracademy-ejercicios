import sys; sys.path.insert(0,'/home/claude/repaso/gen')
import patch
D=patch.Deck(sys.argv[1]); D.tag_all(); F=D.find
O=r'\quad\text{o}\quad '
# --- R1#8: la raíz como paso aparte
D.insert_after(F('x^2=4',title='Ejercicio B · Aislar'),[(r'x=\pm\sqrt{4}','Aplicamos la regla del cuadrado aislado: aparecen los dos signos.')])
D.set_reason(F(r'x=\pm2',title='Ejercicio B · Aislar'),r'Calculamos la raíz principal: $\sqrt{4}=2$.')
D.insert_after(F('(x+3)^2=16'),[(r'x+3=\sqrt{16}'+O+r'x+3=-\sqrt{16}','Aplicamos la regla del cuadrado aislado.')])
D.set_reason(F(r'x+3=4\quad\text{o}\quad x+3=-4'),r'Calculamos la raíz principal: $\sqrt{16}=4$.')
D.insert_after(F('(x+1)^2=-4'),[(r'x+1=\pm i\sqrt{4}',r'Aplicamos la regla del cuadrado negativo, con $d=4$.')])
D.set_reason(F(r'x+1=\pm2i'),r'Calculamos la raíz principal: $\sqrt{4}=2$.')
D.insert_after(F('(x-1)^2=4'),[(r'x-1=\sqrt{4}'+O+r'x-1=-\sqrt{4}','Aplicamos la regla del cuadrado aislado.')])
D.set_reason(F(r'x-1=2\quad\text{o}\quad x-1=-2'),r'Calculamos la raíz principal: $\sqrt{4}=2$.')
# --- R1#1: la identidad 4a f(x) = (2ax+b)^2 − Δ, paso a paso
a=F(r'f(x)=ax^2+bx+c,\quad a\ne0')
D.insert_after(a,[
 (r'4af(x)=4a(ax^2+bx+c)',r'Multiplicamos ambos miembros por $4a$.'),
 (r'4af(x)=4a^2x^2+4abx+4ac',r'Distribuimos el factor $4a$.'),
 (r'4af(x)=4a^2x^2+4abx+b^2-b^2+4ac',r'Sumamos y restamos $b^2$: el valor no cambia.'),
 (r'4af(x)=(2ax+b)^2-b^2+4ac',r'Reconocemos el cuadrado: $(2ax+b)^2=4a^2x^2+4abx+b^2$.'),
 (r'4af(x)=(2ax+b)^2-(b^2-4ac)',r'Sacamos el signo menos como factor común de los dos últimos términos.')])
D.set_reason(F(r'4af(x)=(2ax+b)^2-\Delta'),r'Usamos la definición $\Delta=b^2-4ac$.')
# --- R1#2 y #12: el caso complejo sin saltos
D.insert_after(F('(is)^2=-d'),[
 (r'u^2=-d','Esta es la ecuación que queremos resolver.'),
 (r'u^2=(is)^2',r'Reemplazamos $-d$ por $(is)^2$, que vale lo mismo.'),
 (r'u^2-(is)^2=0',r'Restamos $(is)^2$ en ambos miembros.'),
 (r'(u-is)(u+is)=0','Factorizamos la diferencia de cuadrados; la identidad también vale con complejos.'),
 (r'u-is=0'+O+r'u+is=0','Aplicamos producto nulo, que también vale en los complejos.')])
D.set_reason(F(r'u=is\quad\text{o}\quad u=-is'),r'Despejamos $u$ en cada igualdad: no hay otros valores.')
i=F('i^2=-1')[0]
D.set_reading(i,'Usamos sin demostrar la construcción del cuerpo complejo, sus leyes distributivas, la conmutatividad del producto y el producto nulo: en los complejos también se puede dividir por todo número distinto de cero. No situamos estas raíces en el eje real.')
# --- R1#4: Caso 1, las raíces con la fórmula
D.insert_after(F(r'\Delta=4'),[
 (r'x=\frac{-(-4)\pm\sqrt{4}}{2\cdot1}',r'Sustituimos $a$, $b$ y $\Delta$ en la fórmula general.'),
 (r'x=\frac{4\pm\sqrt{4}}{2\cdot1}','El opuesto de menos cuatro es cuatro.'),
 (r'x=\frac{4\pm2}{2\cdot1}',r'Calculamos la raíz principal: $\sqrt{4}=2$.'),
 (r'x=\frac{4\pm2}{2}','Calculamos el producto del denominador.'),
 (r'x_1=\frac{4+2}{2},\quad x_2=\frac{4-2}{2}','Separamos los dos signos.'),
 (r'x_1=\frac{6}{2},\quad x_2=\frac{2}{2}','Calculamos cada numerador.'),
 (r'x_1=3,\quad x_2=1',r'Calculamos cada cociente: son los cortes $(3,0)$ y $(1,0)$ de la figura.')])
# --- R1#3: Casos 2 y 3 con su discriminante
D.insert_after(F(r'\Delta=0\quad\Longrightarrow\quad x_1=x_2=-\frac{b}{2a}'),[
 (r'x^2-4x+4=0,\quad a=1,\ b=-4,\ c=4','Leemos los coeficientes del ejemplo.'),
 (r'\Delta=(-4)^2-4\cdot1\cdot4','Sustituimos en la definición de delta.'),
 (r'\Delta=16-4\cdot1\cdot4','Calculamos la potencia.'),
 (r'\Delta=16-16','Calculamos el producto.'),
 (r'\Delta=0','Calculamos la resta: es cero.')])
D.insert_after(F(r'\Delta<0\quad\Longrightarrow\quad\text{sin raíces reales}'),[
 (r'x^2-4x+5=0,\quad a=1,\ b=-4,\ c=5','Leemos los coeficientes del ejemplo.'),
 (r'\Delta=(-4)^2-4\cdot1\cdot5','Sustituimos en la definición de delta.'),
 (r'\Delta=16-4\cdot1\cdot5','Calculamos la potencia.'),
 (r'\Delta=16-20','Calculamos el producto.'),
 (r'\Delta=-4','Calculamos la resta: es negativo.'),
 (r'x^2-4x+5=x^2-4x+4+1','Escribimos cinco como cuatro más uno.'),
 (r'x^2-4x+5=(x-2)^2+1',r'Reconocemos el cuadrado perfecto: $x^2-4x+4=(x-2)^2$.')])
# --- R1#9: el extremo, una operación por paso
D.insert_after(F(r'(x-h)^2\ge0,\quad (x-h)^2=0\Longleftrightarrow x=h'),[
 (r'a>0:\quad a(x-h)^2\ge0',r'Multiplicamos por $a>0$: el orden se conserva.'),
 (r'a>0:\quad a(x-h)^2+k\ge k',r'Sumamos $k$ en ambos miembros.'),
 (r'a>0:\quad f(x)\ge k',r'El miembro izquierdo es $f(x)$: $k$ es su menor valor.'),
 (r'a<0:\quad a(x-h)^2\le0',r'Multiplicamos por $a<0$: el orden se invierte.'),
 (r'a<0:\quad a(x-h)^2+k\le k',r'Sumamos $k$ en ambos miembros.'),
 (r'a<0:\quad f(x)\le k',r'El miembro izquierdo es $f(x)$: $k$ es su mayor valor.')])
D.set_reason(F(r'a>0\Rightarrow f(x)\ge k;\quad a<0\Rightarrow f(x)\le k'),'Reunimos los dos casos en una sola línea.')
# --- R1#10 y #15: notas al pie exactas
D.set_reading(F(r'(x-h)^2=-\frac ka')[0],r'Si $-\frac{k}{a}$ es positivo hay dos cortes; si es cero, un contacto; si es negativo, ningún corte real. Esto vale para parábolas que abren arriba o abajo.')
D.set_reading(F(r'x_1=\frac{-b+\sqrt{\Delta}}{2a}')[0],r'Los subíndices solo distinguen los dos resultados. Con $\Delta>0$: si $a>0$ entonces $x_1>x_2$, y si $a<0$ entonces $x_1<x_2$.')
# --- R1#6: Ejercicio A del vértice: leer a, h, k y unir con la leyenda
D.insert_after(F('-(x-1)^2+4-4=0-4'),[
 (r'-(x-1)^2+4=a(x-h)^2+k','Comparamos con la forma del vértice.'),
 (r'a=-1,\quad h=1,\quad k=4',r'Leemos los tres valores: el vértice es $V=(1,4)$.'),
 (r'-(x-1)^2+4=-(x^2-2x+1)+4','Desarrollamos el cuadrado del binomio.'),
 (r'-(x-1)^2+4=-x^2+2x-1+4','Distribuimos el signo menos.'),
 (r'-(x-1)^2+4=-x^2+2x+3',r'Sumamos $-1+4$: es la función escrita bajo la figura.')],before=True)
# --- R1#7: los factores se buscan, no aparecen
D.insert_after(F('(x+8)(x-5)=0'),[
 (r'8\cdot(-5)=-40',r'Buscamos dos números de producto $-40$ y suma $3$. Probamos $8$ y $-5$: el producto sirve.'),
 (r'8+(-5)=3','La suma también sirve.'),
 (r'(x+8)(x-5)=x^2-5x+8x-40','Comprobamos los factores mediante la distributiva.'),
 (r'(x+8)(x-5)=x^2+3x-40','Reunimos los términos lineales.')],before=True)
D.set_reason(F('(x+8)(x-5)=0'),'Reemplazamos el trinomio por su factorización comprobada.')
D.insert_after(F('(x-3)(x-7)=0'),[
 (r'(-3)(-7)=21',r'Buscamos dos números de producto $21$ y suma $-10$. Probamos $-3$ y $-7$: el producto sirve.'),
 (r'-3+(-7)=-10','La suma también sirve.'),
 (r'(x-3)(x-7)=x^2-7x-3x+21','Comprobamos los factores mediante la distributiva.'),
 (r'(x-3)(x-7)=x^2-10x+21','Reunimos los términos lineales.')],before=True)
D.set_reason(F('(x-3)(x-7)=0'),'Reemplazamos el trinomio por su factorización comprobada.')
# --- R1#11: comprobar la restricción del jardín
D.insert_after(F(r'x=3\quad\text{o}\quad x=7',title='jardín'),[(r'0<3<10\quad\text{y}\quad 0<7<10',r'Las dos medidas cumplen la condición $0<x<10$: ambas se aceptan.')])
# --- R2: por qué 4a y por qué b²
D.set_reason(F('4a(ax^2+bx+c)=0'),r'Multiplicamos ambos miembros por $4a$: así el primer término será un cuadrado, $4a^2x^2=(2ax)^2$.')
D.set_reason(F('4a^2x^2+4abx+b^2=-4ac+b^2'),r'Sumamos $b^2$ en ambos miembros: es lo que falta para el cuadrado de $2ax+b$.')
D.insert_after(F('4a^2x^2+4abx+b^2=-4ac+b^2'),[(r'(2ax)^2+2(2ax)b+b^2=-4ac+b^2',r'Escribimos cada término como en $u^2+2uv+v^2$, con $u=2ax$ y $v=b$.')])

# --- Secuencias nuevas (R2: símbolos, cómo se buscan los factores; R1#5: el vértice con números)
D.save(); D.ensure_containers(); D.touched={}
D.new_sequence(F(r'u^2=k,\quad k>0'),D.idx('Fundamentos que usaremos'),'Cómo se leen los símbolos',[
 (r'a\ne0','Se lee «a distinto de cero».'),
 (r'k\ge0,\quad k>0','Se leen «ka mayor o igual que cero» y «ka mayor que cero».'),
 (r'x\in\mathbb{R}','Se lee «equis pertenece a los reales»: equis es un número real.'),
 (r'x=\pm2',r'Se lee «equis igual a más o menos dos»: abrevia dos valores, $x=2$ o $x=-2$.'),
 (r'P\Longrightarrow Q','Se lee «si P, entonces Q».'),
 (r'P\Longleftrightarrow Q','Se lee «P si y solo si Q»: cada afirmación obliga a la otra.'),
 (r'\mathbb{Q},\quad \mathbb{C}','Racionales: cocientes de enteros con divisor no nulo. Complejos: se presentan en la parte 2.'),
 (r'\Delta','Letra griega delta mayúscula: nombrará un número que se define en la parte 2.')])
D.new_sequence(F(r'u^2=k,\quad k>0'),D.idx('Ejercicio A · Factorizar y resolver',last=False)-1,'Cómo se buscan los dos números',[
 (r'x^2-7x+12=(x+m)(x+n)',r'Buscamos dos números $m$ y $n$ que cumplan esta igualdad para todo $x$.'),
 (r'(x+m)(x+n)=x^2+nx+mx+mn','Distribuimos cada término del primer factor sobre el segundo.'),
 (r'(x+m)(x+n)=x^2+(m+n)x+mn',r'Sacamos $x$ como factor común de los dos términos lineales.'),
 (r'm+n=-7,\quad mn=12',r'Comparamos con $x^2-7x+12$: la suma debe ser $-7$ y el producto $12$.'),
 (r'12=1\cdot12=2\cdot6=3\cdot4','Listamos las parejas de enteros positivos cuyo producto es doce.'),
 (r'(-3)(-4)=12,\quad (-3)+(-4)=-7','Producto positivo y suma negativa: los dos son negativos. Sirve la pareja tres y cuatro.'),
 (r'm=-3,\quad n=-4','Elegimos esos dos números. Si ninguna pareja entera sirve, se usa la fórmula de la parte 2.')])
D.new_sequence(F(r'0=a(x-h)^2+k'),D.idx('De la identidad al vértice'),'El vértice con números',[
 (r'f(x)=x^2-5x+6,\quad a=1,\ b=-5,\ c=6','Tomamos la función de la figura que sigue y leemos sus coeficientes.'),
 (r'h=-\frac{-5}{2\cdot1}',r'Sustituimos en $h=-\frac{b}{2a}$.'),
 (r'h=\frac{5}{2\cdot1}','El opuesto de menos cinco es cinco.'),
 (r'h=\frac{5}{2}','Calculamos el producto del denominador.'),
 (r'\Delta=(-5)^2-4\cdot1\cdot6','Sustituimos en la definición de delta.'),
 (r'\Delta=25-4\cdot1\cdot6','Calculamos la potencia.'),
 (r'\Delta=25-24','Calculamos el producto.'),
 (r'\Delta=1','Calculamos la resta.'),
 (r'k=-\frac{1}{4\cdot1}',r'Sustituimos en $k=-\frac{\Delta}{4a}$.'),
 (r'k=-\frac{1}{4}',r'Calculamos el producto del denominador: el vértice es $V=(\frac{5}{2},-\frac{1}{4})$.')])
print('parches aplicados; láminas:',len(D.slides))
