#!/usr/bin/env python3
"""Lote 28 · Determinantes: comprobación exacta de las cuentas de las hojas."""
from fractions import Fraction as Fr
import itertools, sys
err = []
def ok(c, m):
    if not c: err.append(m)
def det2(a, b, c, d): return a*d - b*c
# H01 · ejemplos y ejercicios
ok(det2(3, 5, 2, 4) == 2, 'H01 ej1'); ok(det2(-2, 3, 4, -1) == -10, 'H01 ej2'); ok(det2(6, 9, 4, 6) == 0, 'H01 ej3')
ok(Fr(3, 2)*6 == 9 and Fr(3, 2)*4 == 6, 'H01 ej3 múltiplo')
for x in (3, -2): ok(det2(x, 2, 3, x - 1) == 0 and x*x - x - 6 == 0, 'H01 ej4 x=%d' % x)
ok(det2(5, -2, 3, 4) == 26, 'H01 A'); ok(det2(1, 2, 3, 4) == -2, 'H01 error frecuente')
for k in (6, -6): ok(det2(k, 4, 9, k) == 0, 'H01 B k=%d' % k)
ok(Fr(3, 2)*4 == 6 and Fr(3, 2)*6 == 9 and Fr(-3, 2)*4 == -6 and Fr(-3, 2)*(-6) == 9, 'H01 B múltiplos')
ok(det2(30, 10, 10, 40) == 1100 and (30 + 10, 10 + 40) == (40, 50), 'H01 C')
# H01 · identidades (se prueban en una rejilla de enteros; son identidades polinómicas de grado <= 4)
R = range(-3, 4)
for a, b, c, d in itertools.product(R, repeat=4):
    ok((a + b)*(c + d) - 2*b*c - a*c - b*d == a*d - b*c, 'H01 rectángulo menos piezas')
    ok((a*a + c*c)*(b*b + d*d) - (a*b + c*d)**2 == (a*d - b*c)**2, 'H01 área al cuadrado')
# figura de la animación: a=3, c=1, b=1, d=2 (área por la fórmula del cordón)
P = [(0, 0), (3, 1), (4, 3), (1, 2)]
sh = sum(P[i][0]*P[(i + 1) % 4][1] - P[(i + 1) % 4][0]*P[i][1] for i in range(4))
ok(Fr(abs(sh), 2) == det2(3, 1, 1, 2) == 5, 'H01 figura')
# H02 · tercer orden
def det3(m):
    (a, b, c), (d, e, f), (g, h, i) = m
    return a*(e*i - f*h) - b*(d*i - f*g) + c*(d*h - e*g)
ok(det3([[1, 2, 3], [0, 4, 5], [1, 0, 6]]) == 22 and (24, -5, -4) == (4*6 - 5*0, 0*6 - 5*1, 0*0 - 4*1), 'H02 ej1')
ok(det3([[2, -1, 0], [3, 1, -2], [-1, 4, 5]]) == 39 and 1*5 - (-2)*4 == 13 and 3*5 - (-2)*(-1) == 13, 'H02 ej2')
ok(det3([[2, 5, -1], [0, 3, 4], [0, 0, -2]]) == -12 == 2*3*(-2), 'H02 ej3')
for x in (2, -1): ok(det3([[x, 1, 0], [2, x, 1], [0, 1, 1]]) == 0 == x*x - x - 2, 'H02 ej4 x=%d' % x)
ok(det3([[3, 0, 2], [1, -1, 4], [2, 1, 0]]) == -6, 'H02 A')
ok(det3([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == 0 and (45 - 48, 36 - 42, 32 - 35) == (-3, -6, -3), 'H02 B')
ok(all(c1 - 2*c2 + c3 == 0 for c1, c2, c3 in zip((1, 4, 7), (2, 5, 8), (3, 6, 9))), 'H02 B combinación')
ok(det3([[40, 10, 5], [0, 30, 5], [0, 0, 20]]) == 24000 and 30*20 == 600, 'H02 C')
for m in itertools.product(range(-2, 3), repeat=9):
    if m[0] % 2 or m[4] % 2: continue  # submuestra de la rejilla (identidad polinómica)
    a, b, c, d, e, f, g, h, i = m
    ok(det3([[a, b, c], [d, e, f], [g, h, i]]) == a*e*i + b*f*g + c*d*h - c*e*g - a*f*h - b*d*i, 'H02 seis productos')
for h in (Fr(-2), Fr(0), Fr(5, 2)): ok(det3([[2, 1, Fr(1, 2)], [0, 2, Fr(1, 2)], [0, 0, h]]) == 4*h, 'H02 escena volumen')
# H03 · regla de Sarrus
def sar(m):
    (a, b, c), (d, e, f), (g, h, i) = m
    baj = (a*e*i, b*f*g, c*d*h); sub = (g*e*c, h*f*a, i*d*b)
    return baj, sub, sum(baj) - sum(sub)
def chk(m, baj, sub, D, t):
    B, S_, d = sar(m); ok(B == tuple(baj) and S_ == tuple(sub) and d == D == det3(m), t)
chk([[1, 2, 3], [0, 4, 5], [1, 0, 6]], (24, 10, 0), (12, 0, 0), 22, 'H03 ej1')
chk([[2, -1, 0], [3, 1, -2], [-1, 4, 5]], (10, -2, 0), (0, -16, -15), 39, 'H03 ej2'); ok(10 - 2 + 0 == 8 and 0 - 16 - 15 == -31, 'H03 ej2 sumas')
chk([[Fr(1, 2), 1, 0], [2, 4, 1], [0, 6, 2]], (4, 0, 0), (0, 3, 4), -3, 'H03 ej3')
for x in range(-4, 5):
    B, S_, d = sar([[x, 1, 1], [1, x, 1], [1, 1, 2]])
    ok(B == (2*x*x, 1, 1) and S_ == (x, x, 2) and d == 2*x*x - 2*x == 2*x*(x - 1), 'H03 ej4 polinomio')
for x in (0, 1): ok(det3([[x, 1, 1], [1, x, 1], [1, 1, 2]]) == 0, 'H03 ej4 raíz')
chk([[2, 0, 1], [1, 3, -1], [0, 4, 2]], (12, 0, 4), (0, -8, 0), 24, 'H03 A')
for k in range(-4, 5):
    B, S_, d = sar([[k, 2, 0], [2, k, 0], [1, 1, 3]]); ok(B == (3*k*k, 0, 0) and S_ == (0, 0, 12) and d == 3*k*k - 12, 'H03 B polinomio')
for k in (2, -2): ok(det3([[k, 2, 0], [2, k, 0], [1, 1, 3]]) == 0, 'H03 B raíz')
chk([[30, 0, 10], [0, 20, 10], [10, 5, 40]], (24000, 0, 0), (2000, 1500, 0), 20500, 'H03 C'); ok(Fr(20500, 1000) == Fr(41, 2), 'H03 C litros')
# H03 · identidades: Sarrus = desarrollo por la primera fila; variante con filas repetidas; conteo de cuarto orden
import math
G3 = [m for m in itertools.product(range(-2, 3), repeat=9) if not (m[0] % 2 or m[4] % 2)]  # submuestra (identidades polinómicas de grado 1 en cada entrada)
for m in G3:
    a, b, c, d, e, f, g, h, i = m; M = [[a, b, c], [d, e, f], [g, h, i]]
    ok(sar(M)[2] == det3(M) == a*e*i - a*f*h - b*d*i + b*f*g + c*d*h - c*e*g, 'H03 Sarrus = primera fila')
    ok(a*e*i + d*h*c + g*b*f - g*e*c - a*h*f - d*b*i == det3(M), 'H03 variante con filas')
ok(math.factorial(4) == 24 == 4*6 and 24 - 8 == 16, 'H03 cuarto orden: 24 productos')
# H04 · propiedades. Segundo orden: identidades en rejilla de enteros
for a, b, c, d in itertools.product(R, repeat=4):
    D = det2(a, b, c, d)
    ok(det2(c, d, a, b) == -D and det2(b, a, d, c) == -D, 'H04 intercambio 2x2'); ok(det2(a, b, a, b) == 0, 'H04 filas iguales 2x2')
    ok(det2(a, b, 0, d) == a*d == det2(a, 0, c, d), 'H04 triangular 2x2')
    for k in (-2, 0, 3):
        ok(det2(k*a, k*b, c, d) == k*D == det2(a, b, k*c, k*d), 'H04 factor 2x2'); ok(det2(a, b, k*a, k*b) == 0, 'H04 proporcionales 2x2')
        ok(det2(a + k*c, b + k*d, c, d) == D == det2(a, b, c + k*a, d + k*b), 'H04 sumar múltiplo 2x2'); ok(det2(k*a, k*b, k*c, k*d) == k*k*D, 'H04 kA 2x2')
    for a2, b2 in ((1, -2), (3, 2)): ok(det2(a + a2, b + b2, c, d) == D + det2(a2, b2, c, d), 'H04 suma en una fila 2x2')
# H04 · tercer orden (rejilla submuestreada): intercambios, factor, suma, múltiplo, triangular, kA; también por columnas
def tr(M): return [list(r) for r in zip(*M)]
for m in G3:
    a, b, c, d, e, f, g, h, i = m; M = [[a, b, c], [d, e, f], [g, h, i]]; D = det3(M)
    ok(d*b*i + e*c*g + f*a*h - f*b*g - d*c*h - e*a*i == -D == det3([M[1], M[0], M[2]]), 'H04 intercambio filas 1 y 2')
    ok(det3([M[2], M[1], M[0]]) == -D == det3([M[0], M[2], M[1]]), 'H04 intercambio otras filas')
    ok(det3([M[0], M[0], M[2]]) == 0 == det3([M[0], M[1], M[1]]) == det3([M[0], M[1], M[0]]), 'H04 filas iguales')
    ok(det3([[a, b, c], [0, e, f], [0, 0, i]]) == a*e*i == det3([[a, 0, 0], [d, e, 0], [g, h, i]]), 'H04 triangular')
    for k in (-2, 3):
        for r in range(3):
            N_ = [row[:] for row in M]; N_[r] = [k*x for x in N_[r]]; ok(det3(N_) == k*D, 'H04 factor de una fila')
            for r2 in range(3):
                if r2 == r: continue
                N_ = [row[:] for row in M]; N_[r] = [x + k*y for x, y in zip(M[r], M[r2])]; ok(det3(N_) == D, 'H04 sumar múltiplo')
                N_ = [row[:] for row in M]; N_[r] = [k*y for y in M[r2]]; ok(det3(N_) == 0, 'H04 proporcionales')
        ok(det3([[k*x for x in row] for row in M]) == k**3*D, 'H04 kA')
    N_ = [row[:] for row in M]; N_[1] = [x + y for x, y in zip(M[1], (1, -2, 3))]; ok(det3(N_) == D + det3([M[0], [1, -2, 3], M[2]]), 'H04 suma en una fila')
    T_ = tr(M); ok(det3(T_) == D, 'H05 traspuesta 3x3'); ok(det3(tr([T_[1], T_[0], T_[2]])) == -D, 'H04 intercambio de columnas')
    ok(a*e*i + d*h*c + g*b*f - c*e*g - f*h*a - i*b*d == D, 'H05 seis productos de la traspuesta')
# H04 · ejemplos y ejercicios
E1 = [[1, 2, 3], [2, 5, 8], [3, 8, 14]]
ok([x - 2*y for x, y in zip(E1[1], E1[0])] == [0, 1, 2] and [x - 3*y for x, y in zip(E1[2], E1[0])] == [0, 2, 5] and [0 - 0, 2 - 2*1, 5 - 2*2] == [0, 0, 1] and det3(E1) == 1, 'H04 ej1')
E2 = [[6, 9, 12], [1, 2, 3], [2, 1, 5]]
ok(det3(E2) == 15 == 3*det3([[2, 3, 4], [1, 2, 3], [2, 1, 5]]) == -3*det3([[1, 2, 3], [2, 3, 4], [2, 1, 5]]), 'H04 ej2')
ok([2 - 2, 3 - 4, 4 - 6] == [0, -1, -2] and [2 - 2, 1 - 4, 5 - 6] == [0, -3, -1] and [0, -3 + 3, -1 + 6] == [0, 0, 5] and -3*(1*(-1)*5) == 15, 'H04 ej2 pasos')
ok(det3([[2, -1, 3], [4, -2, 6], [7, 0, 1]]) == 0 and det3([[1, 2, 3], [4, 5, 6], [5, 7, 9]]) == 0 and [5 - 1, 7 - 2, 9 - 3] == [4, 5, 6], 'H04 ej3')
ok(2*(-1)*5 == -10 and 2**3*5 == 40, 'H04 ej4')
EA = [[1, 3, 2], [2, 7, 5], [-1, -2, 1]]
ok(det3(EA) == 2 and [2 - 2, 7 - 6, 5 - 4] == [0, 1, 1] and [-1 + 1, -2 + 3, 1 + 2] == [0, 1, 3] and [0, 0, 3 - 1] == [0, 0, 2], 'H04 A')
ok(-1*(-4)*5 == 20 and 3**3*(-4) == -108, 'H04 B')
ok(det2(8, 3, 2, 6) == 42 and det2(40, 15, 10, 30) == 1050 == 25*42 and 1200 - 150 == 1050, 'H04 C')
# H04 · escenas
ok(det2(2, 1, 1, 2) == 3 and det2(1, 2, 2, 1) == -3 and det2(4, 1, 2, 2) == 6 and det2(2, 3, 1, 3) == 3 and det2(2, 1, 1, Fr(1, 2)) == 0, 'H04 escena prop-idea')
for k in (Fr(-1), Fr(0), Fr(3, 2)):
    for t in (Fr(-1), Fr(0), Fr(1, 2), Fr(1)): ok(det2(2*k, 1 + 2*t, k, 2 + t) == 3*k, 'H04 escena prop-vivo')
ok(Fr(2 - Fr(8, 5), 1 - Fr(1, 5)) == Fr(1, 2) == Fr(Fr(19, 5) - 2, Fr(23, 5) - 1) and Fr(2 - 0, 1 + 3) == Fr(1, 2) == Fr(4 - 2, 5 - 1), 'H04 rectas paralelas a u por v')
# H05 · traspuesta
for a, b, c, d in itertools.product(R, repeat=4): ok(det2(a, c, b, d) == det2(a, b, c, d), 'H05 traspuesta 2x2')
ok(det2(3, 5, 2, 4) == 2 == det2(3, 2, 5, 4), 'H05 ej1')
chk([[1, 0, 1], [2, 4, 0], [3, 5, 6]], (24, 0, 10), (12, 0, 0), 22, 'H05 ej2'); ok(tr([[1, 2, 3], [0, 4, 5], [1, 0, 6]]) == [[1, 0, 1], [2, 4, 0], [3, 5, 6]], 'H05 ej2 traspuesta')
chk([[1, 2, 2], [3, 1, 6], [2, 5, 4]], (4, 24, 30), (4, 30, 24), 0, 'H05 ej3'); ok(tr([[1, 2, 2], [3, 1, 6], [2, 5, 4]]) == [[1, 3, 2], [2, 1, 5], [2, 6, 4]], 'H05 ej3 traspuesta')
AS = [[0, 2, -1], [-2, 0, 3], [1, -3, 0]]
chk(AS, (0, 6, -6), (0, 0, 0), 0, 'H05 ej4'); ok(tr(AS) == [[-x for x in row] for row in AS], 'H05 ej4 antisimétrica')
for m in itertools.product(range(-2, 3), repeat=3):
    p, q, r_ = m; ok(det3([[0, p, q], [-p, 0, r_], [-q, -r_, 0]]) == 0, 'H05 ej4 general')
EA5 = [[1, 0, 2], [3, 1, 0], [0, 2, 1]]
chk(EA5, (1, 0, 12), (0, 0, 0), 13, 'H05 A'); chk([[1, 3, 0], [0, 1, 2], [2, 0, 1]], (1, 12, 0), (0, 0, 0), 13, 'H05 A traspuesta'); ok(tr(EA5) == [[1, 3, 0], [0, 1, 2], [2, 0, 1]], 'H05 A matriz traspuesta')
ok(2**3*7 == 56, 'H05 B')
ok(det2(30, 20, 10, 25) == 550 == det2(30, 10, 20, 25) and 11*10000 == 110000 and Fr(110000, 550) == 200, 'H05 C')
for b in (Fr(0), Fr(1), Fr(2), Fr(4), Fr(5)): ok(det2(2, b, 1, 2) == 4 - b == det2(2, 1, b, 2), 'H05 escena trasp-vivo')
# H06 · |AB| = |A| |B|
def mul(A, B): return [[sum(A[r][t]*B[t][c_] for t in range(len(B))) for c_ in range(len(B[0]))] for r in range(len(A))]
def d2(M): return det2(M[0][0], M[0][1], M[1][0], M[1][1])
for a, b, c, d in itertools.product(R, repeat=4):
    for e, f, g, h in itertools.product(range(-2, 3), repeat=4):
        ok((a*e + b*g)*(c*f + d*h) == a*c*e*f + a*d*e*h + b*c*f*g + b*d*g*h, 'H06 primer producto')
        ok((a*f + b*h)*(c*e + d*g) == a*c*e*f + a*d*f*g + b*c*e*h + b*d*g*h, 'H06 segundo producto')
        ok(d2(mul([[a, b], [c, d]], [[e, f], [g, h]])) == a*d*e*h + b*c*f*g - a*d*f*g - b*c*e*h == a*d*(e*h - f*g) - b*c*(e*h - f*g) == (a*d - b*c)*(e*h - f*g), 'H06 demostración 2x2')
import random
random.seed(28)
for _ in range(4000):
    A_ = [[random.randint(-4, 4) for _ in range(3)] for _ in range(3)]; B_ = [[random.randint(-4, 4) for _ in range(3)] for _ in range(3)]
    ok(det3(mul(A_, B_)) == det3(A_)*det3(B_) == det3(mul(B_, A_)), 'H06 tercer orden (muestra aleatoria de enteros)')
A6 = [[1, 2], [3, 4]]; B6 = [[2, 0], [1, 3]]
ok(mul(A6, B6) == [[4, 6], [10, 12]] and d2(mul(A6, B6)) == -12 == 48 - 60 and d2(A6) == -2 and d2(B6) == 6, 'H06 ej1')
ok(mul(B6, A6) == [[2, 4], [10, 14]] and d2(mul(B6, A6)) == -12 == 28 - 40, 'H06 ej2')
A63 = [[1, 2, 3], [0, 4, 5], [1, 0, 6]]; B63 = [[2, 5, -1], [0, 3, 4], [0, 0, -2]]
ok(mul(A63, B63) == [[2, 11, 1], [0, 12, 6], [2, 5, -13]] and det3(A63) == 22 and det3(B63) == -12 and 22*(-12) == -264, 'H06 ej3')
chk([[2, 11, 1], [0, 12, 6], [2, 5, -13]], (-312, 132, 0), (24, 60, 0), -264, 'H06 ej3 Sarrus'); ok(-312 + 132 == -180 and 24 + 60 == 84, 'H06 ej3 sumas')
A64 = [[3, 5], [2, 4]]; C64 = [[2, Fr(-5, 2)], [-1, Fr(3, 2)]]
ok(d2(A64) == 2 and mul(A64, C64) == [[1, 0], [0, 1]] and d2(C64) == Fr(1, 2) == 3 - Fr(5, 2) and d2(mul(mul(A64, A64), A64)) == 8, 'H06 ej4')
ok(d2([[2, 0], [0, 2]]) == 4 and 1 + 1 == 2, 'H06 error frecuente')
ok(mul([[2, 1], [1, 3]], [[1, -1], [2, 4]]) == [[4, 2], [7, 11]] and 44 - 14 == 30 and d2([[2, 1], [1, 3]]) == 5 and d2([[1, -1], [2, 4]]) == 6, 'H06 A')
ok(3*(-2) == -6 and 9*(-2) == -18 and 8*(-6) == -48, 'H06 B')
B6c = [[4, 0], [0, 3]]; A6c = [[1, Fr(1, 2)], [0, 1]]; M6c = [[2, 0], [0, 2]]
ok(d2(B6c) == 12 and d2(A6c) == 1 and d2(M6c) == 4 and mul(A6c, B6c) == [[4, Fr(3, 2)], [0, 3]] and mul(M6c, mul(A6c, B6c)) == [[8, 3], [0, 6]] and 8*6 - 3*0 == 48 and 50*48 == 2400 and Fr(2400, 10000) == Fr(24, 100), 'H06 C')
Ai = [[1, -1], [1, 1]]; Bi = [[2, 1], [0, 1]]
ok(mul(Ai, Bi) == [[2, 0], [2, 2]] and d2(Ai) == 2 and d2(Bi) == 2 and d2(mul(Ai, Bi)) == 4, 'H06 escena prod-idea')
for k in (Fr(-1), Fr(0), Fr(1), Fr(3, 2), Fr(2)): ok(mul([[1, 1], [0, k]], Bi) == [[2, 2], [0, k]] and d2([[2, 2], [0, k]]) == 2*k == d2([[1, 1], [0, k]])*d2(Bi), 'H06 escena prod-vivo')
# H07 · filas i y columnas j
def arma(f, n): return [[f(i, j) for j in range(1, n + 1)] for i in range(1, n + 1)]
M7 = [[2, -1, 0], [3, 1, -2], [-1, 4, 5]]
ok(M7[0][1] == -1 and M7[1][0] == 3 and M7[1][2] == -2 and M7[2][1] == 4 and M7[2] == [-1, 4, 5] and [r[1] for r in M7] == [-1, 1, 4] and M7[2][0] == -1, 'H07 ej1')
ok([(-1)**(1 + j) for j in (1, 2, 3)] == [1, -1, 1] and (-1)**(1 + 2) == -1 and (-1)**(2 + 3) == -1 and (-1)**(3 + 1) == 1, 'H07 signos de posición')
ok(arma(lambda i, j: i + 2*j, 2) == [[3, 5], [4, 6]] and 18 - 20 == -2 == d2([[3, 5], [4, 6]]), 'H07 ej2')
M73 = arma(lambda i, j: i*j, 3)
ok(M73 == [[1, 2, 3], [2, 4, 6], [3, 6, 9]] and [M73[t][t] for t in range(3)] == [1, 4, 9] and [M73[0][2], M73[1][1], M73[2][0]] == [3, 4, 3] and det3(M73) == 0, 'H07 ej3')
M74 = arma(lambda i, j: i + j if i <= j else 0, 3)
ok(M74 == [[2, 3, 4], [0, 4, 5], [0, 0, 6]] and det3(M74) == 48 == 2*4*6, 'H07 ej4')
for m in G3:
    a, b, c, d, e, f, g, h, i = m
    ok(det3([[a, b, c], [d, e, f], [g, h, i]]) == a*(e*i - f*h) - b*(d*i - f*g) + c*(d*h - e*g), 'H07 desarrollo con subíndices')
M7a = [[4, 0, -3], [1, 7, 2], [5, -6, 8]]
ok(M7a[0][2] == -3 and M7a[2][0] == 5 and M7a[1][1] == 7 and [r[2] for r in M7a] == [-3, 2, 8] and 4 + 7 + 8 == 19 and (-3)*7*5 == -105, 'H07 A')
chk(arma(lambda i, j: 2*i - j, 3), (6, 0, -12), (-10, 4, 0), 0, 'H07 B'); ok(arma(lambda i, j: 2*i - j, 3) == [[1, 0, -1], [3, 2, 1], [5, 4, 3]], 'H07 B matriz')
M7c = arma(lambda i, j: 3*(i - 1) + j, 3)
ok(M7c == [[1, 2, 3], [4, 5, 6], [7, 8, 9]] and M7c[1][2] == 6 and M7c[2][1] == 8 and sum(M7c[2]) == 24 and sum(r[0] for r in M7c) == 12 and 1 + 5 + 9 == 15, 'H07 C')
chk(M7c, (45, 84, 96), (105, 48, 72), 0, 'H07 C Sarrus'); ok(45 + 84 + 96 == 225 == 105 + 48 + 72, 'H07 C sumas')
# H08 · regla de Cramer
def cr2(a, b, c, d, e, f):
    D = det2(a, b, c, d); Dx = det2(e, b, f, d); Dy = det2(a, e, c, f); return D, Dx, Dy
for a, b, c, d in itertools.product(R, repeat=4):
    for e, f in itertools.product(range(-2, 3), repeat=2):
        D, Dx, Dy = cr2(a, b, c, d, e, f)
        ok(Dx == e*d - b*f and Dy == a*f - e*c, 'H08 fórmulas')
        ok(a*Dx + b*Dy == e*D and c*Dx + d*Dy == f*D, 'H08 la solución cumple las dos ecuaciones')
        ok(a*e*d - a*b*f + a*b*f - b*e*c == e*(a*d - b*c) and c*e*d - b*c*f + a*d*f - c*e*d == f*(a*d - b*c), 'H08 desarrollo de la comprobación')
        if D != 0:
            for x in range(-2, 3):
                for y in range(-2, 3):
                    if a*x + b*y == e and c*x + d*y == f: ok(Fr(Dx, D) == x and Fr(Dy, D) == y, 'H08 unicidad')
ok(cr2(2, 1, 1, 3, 5, 5) == (5, 10, 5) and 2*2 + 1 == 5 and 2 + 3*1 == 5, 'H08 ej1 y escena cramer-idea')
ok(cr2(3, -2, 5, 4, 4, 3) == (22, 22, -11) and Fr(-11, 22) == Fr(-1, 2) and 3*1 - 2*Fr(-1, 2) == 4 and 5*1 + 4*Fr(-1, 2) == 3, 'H08 ej2')
K = [[1, 1, 1], [2, -1, 1], [1, 2, -1]]; kb = [6, 3, 2]
def cam(M, col, v): return [[v[r] if q == col else M[r][q] for q in range(3)] for r in range(3)]
chk(K, (1, 1, 4), (-1, 2, -2), 7, 'H08 ej3 delta'); chk(cam(K, 0, kb), (6, 2, 6), (-2, 12, -3), 7, 'H08 ej3 delta x')
chk(cam(K, 1, kb), (-3, 6, 4), (3, 2, -12), 14, 'H08 ej3 delta y'); chk(cam(K, 2, kb), (-2, 3, 24), (-6, 6, 4), 21, 'H08 ej3 delta z')
ok(cam(K, 0, kb) == [[6, 1, 1], [3, -1, 1], [2, 2, -1]] and cam(K, 1, kb) == [[1, 6, 1], [2, 3, 1], [1, 2, -1]] and cam(K, 2, kb) == [[1, 1, 6], [2, -1, 3], [1, 2, 2]], 'H08 ej3 matrices')
ok(all(sum(K[r][q]*(1, 2, 3)[q] for q in range(3)) == kb[r] for r in range(3)), 'H08 ej3 comprobación')
for _ in range(3000):  # regla de tercer orden: muestra aleatoria de sistemas con solución entera conocida
    M_ = [[random.randint(-4, 4) for _ in range(3)] for _ in range(3)]; s_ = [random.randint(-5, 5) for _ in range(3)]
    t_ = [sum(M_[r][q]*s_[q] for q in range(3)) for r in range(3)]; D = det3(M_)
    for q in range(3): ok(det3(cam(M_, q, t_)) == D*s_[q], 'H08 Cramer de tercer orden')
ok(cr2(2, 1, 4, 2, 5, 7)[0] == 0 and 2*5 == 10 != 7, 'H08 ej4')
ok(cr2(4, 3, 2, -1, 10, 0) == (-10, -10, -20) and 4*1 + 3*2 == 10 and 2*1 - 2 == 0, 'H08 A')
for k in (Fr(-3), Fr(0), Fr(1, 2), Fr(2), Fr(5)):
    D, Dx, Dy = cr2(k, 1, 1, k, 1, 1); ok(D == k*k - 1 == (k - 1)*(k + 1) and Dx == k - 1 == Dy and Dx/D == 1/(k + 1) and k/(k + 1) + 1/(k + 1) == 1, 'H08 B')
ok(cr2(1, 1, 1, 1, 1, 1)[0] == 0 and cr2(-1, 1, 1, -1, 1, 1)[0] == 0, 'H08 B raíces')
ok(cr2(3, 2, 2, 5, 5400, 6900) == (11, 13200, 9900) and 27000 - 13800 == 13200 and 20700 - 10800 == 9900 and Fr(13200, 11) == 1200 and Fr(9900, 11) == 900 and 3*1200 + 2*900 == 5400 and 2*1200 + 5*900 == 6900, 'H08 C')
for m in (Fr(3), Fr(2), Fr(1), Fr(3, 4), Fr(11, 20)):
    D, Dx, Dy = cr2(2, 1, 1, m, 5, 5); ok(D == 2*m - 1 and Dx == 5*m - 5 and Dy == 5 and 2*Dx/D + Dy/D == 5 and Dx/D + m*Dy/D == 5, 'H08 escena cramer-vivo')
ok(cr2(2, 1, 1, Fr(1, 2), 5, 5)[0] == 0 and cr2(2, 1, 1, 3, 5, 5) == (5, 10, 5), 'H08 escena cramer-vivo extremos')
# H09 · sistemas por determinantes (clasificación)
def sols2(a, b, c, d, e, f):
    """Clasificación exacta por eliminación, sin determinantes: 1 = única, 0 = ninguna, 2 = infinitas."""
    if a*d - b*c != 0: return 1
    filas = [(a, b, e), (c, d, f)]
    if any(r[0] == 0 and r[1] == 0 and r[2] != 0 for r in filas): return 0
    nz = [r for r in filas if r[0] != 0 or r[1] != 0]
    if not nz: return 2
    r0 = nz[0]
    for r in filas:  # con determinante 0 las filas de coeficientes son proporcionales: basta comparar los términos libres
        if r[0]*r0[2] != r0[0]*r[2] or r[1]*r0[2] != r0[1]*r[2]: return 0
    return 2
for a, b, c, d in itertools.product(R, repeat=4):
    for e, f in itertools.product(range(-3, 4), repeat=2):
        D, Dx, Dy = cr2(a, b, c, d, e, f); n_ = sols2(a, b, c, d, e, f)
        if D != 0: ok(n_ == 1, 'H09 caso 1')
        elif Dx != 0 or Dy != 0: ok(n_ == 0, 'H09 caso 2')
        elif (a, b, c, d) != (0, 0, 0, 0): ok(n_ == 2, 'H09 caso 3')
        else: ok((n_ == 2) == (e == 0 and f == 0), 'H09 coeficientes nulos')
        if D == 0 and Dx == 0 and Dy == 0 and a != 0:
            ok(Fr(b*c, a) == d and Fr(e*c, a) == f, 'H09 demostración caso 3')
            for t in (Fr(-2), Fr(0), Fr(1, 3), Fr(5)):
                x = (e - b*t)/Fr(a); ok(a*x + b*t == e and c*x + d*t == f, 'H09 caso 3 familia de soluciones')
ok(cr2(1, 2, 2, 4, 4, 6) == (0, 4, -2) and cr2(1, 2, 2, 4, 4, 8) == (0, 0, 0) and 1*8 - 4*2 == 0, 'H09 escena sis-idea')
for m in (Fr(6), Fr(5), Fr(9, 2), Fr(41, 10)):
    for f in (Fr(6), Fr(8), Fr(10)):
        D, Dx, Dy = cr2(1, 2, 2, m, 4, f); ok(D == m - 4 and Dx == 4*m - 2*f and Dy == f - 8 and Dx/D + 2*Dy/D == 4 and 2*Dx/D + m*Dy/D == f, 'H09 escena sis-vivo')
ok(cr2(1, 2, 2, 6, 4, 10) == (2, 4, 2) and cr2(1, 2, 2, 4, 4, 10) == (0, -4, 2) and cr2(1, 2, 2, 4, 4, 8) == (0, 0, 0), 'H09 escena sis-vivo extremos')
ok(cr2(3, -1, 1, 2, 5, 4) == (7, 14, 7) and 3*2 - 1 == 5 and 2 + 2*1 == 4, 'H09 ej1')
ok(cr2(2, -3, -4, 6, 1, 5)[:2] == (0, 21) and sols2(2, -3, -4, 6, 1, 5) == 0 and -2*1 == -2 != 5, 'H09 ej2')
ok(cr2(2, -3, -4, 6, 1, -2) == (0, 0, 0) and sols2(2, -3, -4, 6, 1, -2) == 2, 'H09 ej3')
for t in (Fr(-1), Fr(0), Fr(2, 3), Fr(4)): ok(2*(1 + 3*t)/2 - 3*t == 1 and -4*(1 + 3*t)/2 + 6*t == -2, 'H09 ej3 familia')
for k in (Fr(-5), Fr(-1), Fr(0), Fr(1, 2), Fr(3), Fr(7)):
    D, Dx, Dy = cr2(1, k, k, 4, 1, 2); ok(D == 4 - k*k == (2 - k)*(2 + k) and Dx == 4 - 2*k == 2*(2 - k) and Dy == 2 - k, 'H09 ej4 determinantes')
    x, y = Dx/D, Dy/D; ok(x == 2/(2 + k) and y == 1/(2 + k) and x + k*y == 1 and k*x + 4*y == 2, 'H09 ej4 solución')
ok(cr2(1, 2, 2, 4, 1, 2) == (0, 0, 0) and cr2(1, -2, -2, 4, 1, 2)[:2] == (0, 8) and sols2(1, -2, -2, 4, 1, 2) == 0, 'H09 ej4 k = 2 y k = -2')
ok(cr2(6, 4, 9, 6, 10, 15) == (0, 0, 0) and (36, 60, 90) == (6*6, 10*6, 6*15) and (4*9, 4*15, 10*9) == (36, 60, 90), 'H09 A')
for t in (Fr(-2), Fr(0), Fr(1), Fr(7, 2)): x = (5 - 2*t)/3; ok(x == (10 - 4*t)/6 and 6*x + 4*t == 10 and 9*x + 6*t == 15, 'H09 A familia')
for m in (Fr(-7), Fr(-1), Fr(0), Fr(1, 2), Fr(3), Fr(9)):
    D, Dx, Dy = cr2(2, m, m, 8, 4, 8); ok(D == 16 - m*m == (4 - m)*(4 + m) and Dx == 32 - 8*m == 8*(4 - m) and Dy == 16 - 4*m == 4*(4 - m), 'H09 B determinantes')
    x, y = Dx/D, Dy/D; ok(x == 8/(4 + m) and y == 4/(4 + m) and 2*x + m*y == 4 and m*x + 8*y == 8, 'H09 B solución')
ok(cr2(2, 4, 4, 8, 4, 8) == (0, 0, 0) and cr2(2, -4, -4, 8, 4, 8)[:2] == (0, 64) and sols2(2, -4, -4, 8, 4, 8) == 0, 'H09 B m = 4 y m = -4')
ok(cr2(2, 3, 4, 6, 6900, 13800) == (0, 0, 0) and 6900*6 == 41400 == 3*13800 and 2*13800 == 27600 == 6900*4, 'H09 C (i)')
ok(2*1500 + 3*1300 == 6900 and 2*1800 + 3*1100 == 6900 and 4*1500 + 6*1300 == 13800 and 4*1800 + 6*1100 == 13800, 'H09 C ejemplos de precios')
ok(cr2(2, 3, 4, 6, 6900, 14000)[1] == -600 == 41400 - 42000 and sols2(2, 3, 4, 6, 6900, 14000) == 0, 'H09 C (ii)')
U3 = [[1, 1, 1]]*3  # advertencia de tercer orden: los cuatro determinantes valen 0 y no hay solución
ok(det3(U3) == 0 and all(det3(cam(U3, q, [1, 2, 3])) == 0 for q in range(3)), 'H09 advertencia de tercer orden')
# H10 · símbolo y notación
ok(det2(3, 1, 2, 4) == 10 == 12 - 2, 'H10 escena nota-idea'); ok(det2(1, 4, 2, 3) == -5, 'H10 ej2 y recuadro')
for a in (Fr(-2), Fr(0), Fr(1, 2), Fr(3), Fr(4)):
    P_ = [(0, 0), (a, 2), (a + 1, 6), (1, 4)]; sh_ = sum(P_[i][0]*P_[(i + 1) % 4][1] - P_[(i + 1) % 4][0]*P_[i][1] for i in range(4))
    ok(det2(a, 1, 2, 4) == 4*a - 2 and abs(sh_)/2 == abs(4*a - 2), 'H10 escena nota-vivo')
ok(det2(Fr(1, 2), 1, 2, 4) == 0 and Fr(1, 2)*4 == 2, 'H10 escena nota-vivo caso cero')
ok(det2(5, 2, 3, 4) == 14 == 20 - 6, 'H10 ej1')
ok(det3([[2, 1, 0], [0, 3, 5], [0, 0, -1]]) == -6 and 3*(-1) - 5*0 == -3 and 0*(-1) - 5*0 == 0 and 2*(-3) - 1*0 + 0 == -6, 'H10 ej3')
ok(det2(1, 2, 3, 4) == -2 and 3*(-2) == -6 and det2(3, 6, 9, 12) == -18 == 36 - 54 == 9*(-2), 'H10 ej4')
ok(det2(1, 0, 0, 1) == 1 == det2(2, 1, 1, 1) and det2(0, 1, 1, 0) == -1, 'H10 errores y B')
ok(det2(-2, 5, 1, 3) == -11 == -6 - 5, 'H10 A')
ok(det2(1800, 1200, 2100, 1400) == 0 and 1800*1400 == 2520000 == 1200*2100 and Fr(7, 6)*1800 == 2100 and Fr(7, 6)*1200 == 1400, 'H10 C')
# H11 · factor de escala de áreas
def ap(A, p): return (A[0][0]*p[0] + A[0][1]*p[1], A[1][0]*p[0] + A[1][1]*p[1])
def cordon(P): return abs(sum(P[i][0]*P[(i + 1) % len(P)][1] - P[(i + 1) % len(P)][0]*P[i][1] for i in range(len(P))))/Fr(2)
random.seed(2811)
for _ in range(4000):  # paralelogramos y triángulos en cualquier posición: área de la imagen = |det A| · área
    A_ = [[random.randint(-4, 4) for _ in range(2)] for _ in range(2)]; p, u_, v_ = [(random.randint(-5, 5), random.randint(-5, 5)) for _ in range(3)]; dA = det2(A_[0][0], A_[0][1], A_[1][0], A_[1][1])
    par = [p, (p[0] + u_[0], p[1] + u_[1]), (p[0] + u_[0] + v_[0], p[1] + u_[1] + v_[1]), (p[0] + v_[0], p[1] + v_[1])]
    ok(cordon([ap(A_, q) for q in par]) == abs(dA)*cordon(par) and cordon(par) == abs(det2(u_[0], v_[0], u_[1], v_[1])), 'H11 paralelogramos')
    ok(cordon([ap(A_, q) for q in par[:3]]) == abs(dA)*cordon(par[:3]), 'H11 triángulos')
    s_, t_ = Fr(random.randint(0, 6), 6), Fr(random.randint(0, 6), 6); q = (p[0] + s_*u_[0] + t_*v_[0], p[1] + s_*u_[1] + t_*v_[1]); Tp, Tu, Tv = ap(A_, p), ap(A_, u_), ap(A_, v_)
    ok(ap(A_, q) == (Tp[0] + s_*Tu[0] + t_*Tv[0], Tp[1] + s_*Tu[1] + t_*Tv[1]), 'H11 linealidad')
    ok(det2(Tu[0], Tv[0], Tu[1], Tv[1]) == dA*det2(u_[0], v_[0], u_[1], v_[1]), 'H11 det(AM) = det A · det M')
AE = [[1, 1], [0, 2]]; LL = [(0, 0), (2, 0), (2, 1), (1, 1), (1, 2), (0, 2)]
ok(cordon(LL) == 3 and cordon([ap(AE, q) for q in LL]) == 6 and det2(1, 1, 0, 2) == 2 and ap(AE, (1, 0)) == (1, 0) and ap(AE, (0, 1)) == (1, 2), 'H11 escena esc-idea')
for q0 in ((0, 0), (1, 0), (0, 1)): ok(cordon([ap(AE, (q0[0] + dx, q0[1] + dy)) for dx, dy in ((0, 0), (1, 0), (1, 1), (0, 1))]) == 2, 'H11 escena esc-idea cuadraditos')
for k in (Fr(-1), Fr(0), Fr(1, 2), Fr(3, 2), Fr(2)): ok(det2(2, 0, 0, k) == 2*k and ap([[2, 0], [0, k]], (0, 1)) == (0, k) and ap([[2, 0], [0, k]], (1, 0)) == (2, 0), 'H11 escena esc-vivo')
ok(det2(3, 1, 1, 2) == 5 and ap([[3, 1], [1, 2]], (1, 0)) == (3, 1) and ap([[3, 1], [1, 2]], (0, 1)) == (1, 2), 'H11 ej1')
A2_ = [[2, -1], [1, 1]]; ok(det2(2, -1, 1, 1) == 3 and ap(A2_, (4, 0)) == (8, 4) and ap(A2_, (0, 3)) == (-3, 3) and det2(8, -3, 4, 3) == 36 and cordon([(0, 0), (8, 4), (-3, 3)]) == 18 == 3*6 and cordon([(0, 0), (4, 0), (0, 3)]) == 6, 'H11 ej2')
A3_ = [[1, 2], [3, 1]]; ok(det2(1, 2, 3, 1) == -5 and ap(A3_, (2, 0)) == (2, 6) and ap(A3_, (0, 3)) == (6, 3) and det2(2, 6, 6, 3) == -30 and 5*6 == 30, 'H11 ej3')
ok(det2(2, 4, 1, 2) == 0 and all(ap([[2, 4], [1, 2]], (x, y)) == ((x + 2*y)*2, (x + 2*y)*1) for x in R for y in R), 'H11 ej4')
ok(det2(4, 1, 2, 3) == 10 and 10*4 == 40, 'H11 A')
for k2, dv in ((5, 1), (3, -1), (4, 0)): ok(k2 - 4 == dv, 'H11 B')
ok(det2(Fr(12, 10), 0, 0, Fr(15, 10)) == Fr(18, 10) == det2(Fr(12, 10), Fr(3, 10), 0, Fr(15, 10)) and Fr(18, 10)*150 == 270 and Fr(12, 10)*10 == 12 and Fr(15, 10)*15 == Fr(45, 2) and 12*Fr(45, 2) == 270, 'H11 C')
# v002 de H03, H04 y H05 (23-nov): cuentas intermedias agregadas por la ley del paso a paso completo
ok((-1)*(-2) == 2 and 2*(-1) == -2 and 10 + (-2) + 0 == 8 and 4*(-2) == -8 and -8*2 == -16 and 5*3 == 15 and 15*(-1) == -15 and 0 + (-16) + (-15) == -31, 'H03 v002 ej2')
ok(Fr(1, 2)*4 == 2 and 2*2 == 4 and 6*Fr(1, 2) == 3 and 0 + 3 + 4 == 7, 'H03 v002 ej3')
for x in R: ok((2*x*x + 1 + 1) - (x + x + 2) == 2*x*x + 2 - 2*x - 2 == 2*x*x - 2*x == 2*x*(x - 1), 'H03 v002 ej4')
ok(2*0**2 - 2*0 == 0 and 2*1**2 - 2*1 == 0, 'H03 v002 ej4 comprobación')
ok(12 + 0 + 4 == 16 and -4*2 == -8 and 16 - (-8) == 24, 'H03 v002 A')
ok(all(3*k*k - 12 == 0 for k in (2, -2)) and 3*4 - 12 == 0 and 12 // 3 == 4, 'H03 v002 B')
ok(30*20 == 600 and 600*40 == 24000 and 10*20 == 200 and 200*10 == 2000 and 5*10 == 50 and 50*30 == 1500 and 2000 + 1500 == 3500 and 24000 - 3500 == 20500 and Fr(20500, 1000) == Fr(41, 2), 'H03 v002 C')
def fila(a, k, b): return tuple(x - k*y for x, y in zip(a, b))
ok(fila((2, 5, 8), 2, (1, 2, 3)) == (0, 1, 2) and tuple(2*x for x in (1, 2, 3)) == (2, 4, 6) and fila((3, 8, 14), 3, (1, 2, 3)) == (0, 2, 5) and tuple(3*x for x in (1, 2, 3)) == (3, 6, 9) and fila((0, 2, 5), 2, (0, 1, 2)) == (0, 0, 1), 'H04 v002 ej1')
ok(fila((2, 3, 4), 2, (1, 2, 3)) == (0, -1, -2) and fila((2, 1, 5), 2, (1, 2, 3)) == (0, -3, -1) and tuple(3*x for x in (0, -1, -2)) == (0, -3, -6) and fila((0, -3, -1), 3, (0, -1, -2)) == (0, 0, 5), 'H04 v002 ej2')
ok(fila((5, 7, 9), 1, (1, 2, 3)) == (4, 5, 6) and 2*(-1)*5 == -10 and tuple(2*x for x in (1, 3, 2)) == (2, 6, 4) and fila((2, 7, 5), 2, (1, 3, 2)) == (0, 1, 1) and 3*3*3 == 27, 'H04 v002 ej3, ej4, A, B')
ok(8*6 == 48 and 3*2 == 6 and 48 - 6 == 42 and 25*42 == 1050, 'H04 v002 C')
# H04 · animación prop-idea (lectura y figuras chicas): 3, −3, 6, 3, 0
ok(det2(2, 1, 1, 2) == 4 - 1 == 3 and det2(1, 2, 2, 1) == 1 - 4 == -3 and det2(4, 1, 2, 2) == 8 - 2 == 6 and det2(2, 3, 1, 3) == 6 - 3 == 3 and det2(2, 1, 1, Fr(1, 2)) == 1 - 1 == 0, 'H04 v002 prop-idea')
# H04 · prop-vivo: 2k(2+t) = 4k+2kt, (1+2t)k = k+2kt, resta 3k
for k_ in [Fr(n, 10) for n in range(-10, 16)]:
    for t_ in [Fr(n, 10) for n in range(-10, 11)]:
        ok(2*k_*(2 + t_) == 4*k_ + 2*k_*t_ and (1 + 2*t_)*k_ == k_ + 2*k_*t_ and det2(2*k_, 1 + 2*t_, k_, 2 + t_) == 3*k_, 'H04 v002 prop-vivo')
ok(24 + 0 + 10 == 34 and 4 + 24 + 30 == 58 and 4 + 30 + 24 == 58 and 0 + 6 + (-6) == 0 and 1 + 0 + 12 == 13 and 1 + 12 + 0 == 13, 'H05 v002 sumas')
ok(30*25 == 750 and 10*20 == 200 and 750 - 200 == 550 and 200*550 == 110000 == 11*10000, 'H05 v002 C')
for b_ in [Fr(n, 10) for n in range(0, 51)]: ok(det2(2, b_, 1, 2) == 4 - b_ == det2(2, 1, b_, 2), 'H05 v002 trasp-vivo')
# v002 de H06, H07 y H08 (23-nov, segunda corrida): cuentas intermedias agregadas por la ley del paso a paso completo
def mm(A, B): return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def sarrus(m):
    (a, b, c), (d, e, f), (g, h, i) = m
    return (a*e*i, b*f*g, c*d*h), (g*e*c, h*f*a, i*d*b)
# H06 · prod-idea (lectura) y prod-vivo
A6 = [[1, -1], [1, 1]]; B6 = [[2, 1], [0, 1]]
ok(1*1 == 1 and (2*1, 1*0) == (2, 0) and 2 - 0 == 2 and (1*2 + (-1)*0, 1*1 + (-1)*1, 1*2 + 1*0, 1*1 + 1*1) == (2 + 0, 1 - 1, 2 + 0, 1 + 1) == (2, 0, 2, 2) and mm(A6, B6) == [[2, 0], [2, 2]] and (2*2, 0*2) == (4, 0) and 4 - 0 == 4 and (1*1, (-1)*1) == (1, -1) and 1 - (-1) == 1 + 1 == 2 and 2*2 == 4, 'H06 v002 prod-idea')
for k_ in [Fr(n, 20) for n in range(-20, 41)]:
    AB = mm([[1, 1], [0, k_]], B6)
    ok(AB == [[2, 2], [0, k_]] and (1*2 + 1*0, 1*1 + 1*1, 0*2 + k_*0, 0*1 + k_*1) == (2, 2, 0, k_) and det2(1, 1, 0, k_) == k_ - 0 == k_ and det2(2, 2, 0, k_) == 2*k_ - 0 == k_*2, 'H06 v002 prod-vivo')
ok((1*2 + 2*1, 1*0 + 2*3, 3*2 + 4*1, 3*0 + 4*3) == (2 + 2, 0 + 6, 6 + 4, 0 + 12) == (4, 6, 10, 12) and 6 - 0 == 6, 'H06 v002 ej1')
ok((2*1 + 0*3, 2*2 + 0*4, 1*1 + 3*3, 1*2 + 3*4) == (2 + 0, 4 + 0, 1 + 9, 2 + 12) == (2, 4, 10, 14), 'H06 v002 ej2')
A63 = [[1, 2, 3], [0, 4, 5], [1, 0, 6]]; B63 = [[2, 5, -1], [0, 3, 4], [0, 0, -2]]
ok(2*3 == 6 and 6*(-2) == -12 and 22*12 == 264 and mm(A63, B63) == [[2, 11, 1], [0, 12, 6], [2, 5, -13]], 'H06 v002 ej3 producto')
ok((2 + 0 + 0, 5 + 6 + 0, -1 + 8 - 6, 0 + 0 + 0, 0 + 12 + 0, 0 + 16 - 10, 2 + 0 + 0, 5 + 0 + 0, -1 + 0 - 12) == (2, 11, 1, 0, 12, 6, 2, 5, -13), 'H06 v002 ej3 entradas')
ok(sarrus(mm(A63, B63)) == ((-312, 132, 0), (24, 60, 0)) and 2*12 == 24 and 24*(-13) == -312 and 11*6 == 66 and 66*2 == 132 and 5*6 == 30 and 30*2 == 60 and -312 + 132 + 0 == -180 and 24 + 60 + 0 == 84 and -180 - 84 == -264, 'H06 v002 ej3 Sarrus')
C6 = [[2, Fr(-5, 2)], [-1, Fr(3, 2)]]
ok(2*2*2 == 8 and mm([[3, 5], [2, 4]], C6) == [[1, 0], [0, 1]] and (6 - 5, Fr(-15, 2) + Fr(15, 2), 4 - 4, -5 + 6) == (1, 0, 0, 1) and 3*Fr(-5, 2) == Fr(-15, 2) and 5*Fr(3, 2) == Fr(15, 2) and 2*Fr(-5, 2) == -5 and 4*Fr(3, 2) == 6 and 2*Fr(3, 2) == 3 and Fr(-5, 2)*(-1) == Fr(5, 2) and 3 - Fr(5, 2) == Fr(6, 2) - Fr(5, 2) == Fr(1, 2), 'H06 v002 ej4')
ok(det2(2, 0, 0, 2) == 4 - 0 == 4, 'H06 v002 error frecuente')
ok((2 + 2, -2 + 4, 1 + 6, -1 + 12) == (4, 2, 7, 11) and mm([[2, 1], [1, 3]], [[1, -1], [2, 4]]) == [[4, 2], [7, 11]] and 6 - 1 == 5 and 4 - (-2) == 4 + 2 == 6, 'H06 v002 A')
ok(3**2 == 9 and 9*(-2) == -18 and 2*2*2 == 8 and 8*(-6) == -48, 'H06 v002 B')
A6c = [[1, Fr(1, 2)], [0, 1]]; B6c = [[4, 0], [0, 3]]; M6c = [[2, 0], [0, 2]]
ok(12 - 0 == 12 and 1 - 0 == 1 and 4 - 0 == 4 and 4*1*12 == 4*12 == 48 and mm(A6c, B6c) == [[4, Fr(3, 2)], [0, 3]] and mm(M6c, mm(A6c, B6c)) == [[8, 3], [0, 6]] and 2*Fr(3, 2) == 3 and 8*6 - 3*0 == 48 - 0 == 48 and 50*48 == 2400 and Fr(2400, 10000) == Fr(24, 100), 'H06 v002 C')
# H07 · lecturas y cuentas intermedias
NUM7 = [2, -1, 0, 3, 1, -2, -1, 4, 5]
for i_ in (1, 2, 3):
    for j_ in (1, 2, 3):
        ok((-1)**(i_ + j_) == (1 if (i_ + j_) % 2 == 0 else -1), 'H07 v002 signo')
        ok(NUM7[3*(i_ - 1):3*i_][j_ - 1] == [NUM7[j_ - 1], NUM7[2 + j_], NUM7[5 + j_]][i_ - 1] == NUM7[3*(i_ - 1) + j_ - 1], 'H07 v002 filcol-vivo fila y columna')
ok(3*3 == 9 and (1 + 2, 1 + 4, 2 + 2, 2 + 4) == (3, 5, 4, 6) and [[i_ + 2*j_ for j_ in (1, 2)] for i_ in (1, 2)] == [[3, 5], [4, 6]], 'H07 v002 ej2')
ok([[i_*j_ for j_ in (1, 2, 3)] for i_ in (1, 2, 3)] == [[1, 2, 3], [2, 4, 6], [3, 6, 9]] and (2*1, 2*2, 2*3) == (2, 4, 6), 'H07 v002 ej3')
ok([[i_ + j_ if i_ <= j_ else 0 for j_ in (1, 2, 3)] for i_ in (1, 2, 3)] == [[2, 3, 4], [0, 4, 5], [0, 0, 6]] and 2*4 == 8 and 8*6 == 48, 'H07 v002 ej4')
ok((-3)*7 == -21 and (-21)*5 == -105 and 4 + 7 + 8 == 19, 'H07 v002 A')
M7 = [[2*i_ - j_ for j_ in (1, 2, 3)] for i_ in (1, 2, 3)]
ok(M7 == [[1, 0, -1], [3, 2, 1], [5, 4, 3]] and (2*1, 2*2, 2*3) == (2, 4, 6) and sarrus(M7) == ((6, 0, -12), (-10, 4, 0)) and 2*3 == 6 and (-3)*4 == -12 and 10*(-1) == -10 and 6 + 0 + (-12) == -6 and -10 + 4 + 0 == -6 and -6 - (-6) == -6 + 6 == 0 and det3(M7) == 0, 'H07 v002 B')
M7c = [[3*(i_ - 1) + j_ for j_ in (1, 2, 3)] for i_ in (1, 2, 3)]
ok(M7c == [[1, 2, 3], [4, 5, 6], [7, 8, 9]] and (3*0, 3*1, 3*2) == (0, 3, 6) and 3*1 + 3 == 3 + 3 == 6 and 3*2 + 2 == 6 + 2 == 8 and sarrus(M7c) == ((45, 84, 96), (105, 48, 72)) and (5*9, 12*7, 12*8, 35*3, 48*1, 36*2) == (45, 84, 96, 105, 48, 72) and 45 + 84 + 96 == 225 == 105 + 48 + 72, 'H07 v002 C')
# H08 · lecturas y cuentas intermedias
ok((2*3, 1*1, 6 - 1) == (6, 1, 5) and (5*3, 1*5, 15 - 5) == (15, 5, 10) and (2*5, 5*1, 10 - 5) == (10, 5, 5) and Fr(10, 5) == 2 and Fr(5, 5) == 1 and 2*2 + 1 == 4 + 1 == 5 and 2 + 3*1 == 2 + 3 == 5, 'H08 v002 cramer-idea y ej1')
for m_ in [Fr(n, 20) for n in range(10, 61)]:
    ok(det2(2, 1, 1, m_) == 2*m_ - 1 and det2(5, 1, 5, m_) == 5*m_ - 5 and det2(2, 5, 1, 5) == 10 - 5 == 5, 'H08 v002 cramer-vivo')
    if 2*m_ - 1: ok(2*((5*m_ - 5)/(2*m_ - 1)) + 5/(2*m_ - 1) == 5 and (5*m_ - 5)/(2*m_ - 1) + m_*5/(2*m_ - 1) == 5, 'H08 v002 cramer-vivo solución')
ok(12 - (-10) == 22 and 16 - (-6) == 22 and Fr(-11, 22) == Fr(-1, 2) and 3 - (-1) == 4 and 5 + (-2) == 3 and 2*Fr(-1, 2) == -1 and 4*Fr(-1, 2) == -2, 'H08 v002 ej2')
D8 = [[1, 1, 1], [2, -1, 1], [1, 2, -1]]; DX8 = [[6, 1, 1], [3, -1, 1], [2, 2, -1]]; DY8 = [[1, 6, 1], [2, 3, 1], [1, 2, -1]]; DZ8 = [[1, 1, 6], [2, -1, 3], [1, 2, 2]]
ok(sarrus(D8) == ((1, 1, 4), (-1, 2, -2)) and 1 + 1 + 4 == 6 and -1 + 2 + (-2) == -1 and 6 - (-1) == 6 + 1 == 7 == det3(D8), 'H08 v002 ej3 Δ')
ok(sarrus(DX8) == ((6, 2, 6), (-2, 12, -3)) and (-6)*(-1) == 6 and 6 + 2 + 6 == 14 and -2 + 12 + (-3) == 7 and 14 - 7 == 7 == det3(DX8), 'H08 v002 ej3 Δx')
ok(sarrus(DY8) == ((-3, 6, 4), (3, 2, -12)) and -3 + 6 + 4 == 7 and 3 + 2 + (-12) == -7 and 7 - (-7) == 7 + 7 == 14 == det3(DY8), 'H08 v002 ej3 Δy')
ok(sarrus(DZ8) == ((-2, 3, 24), (-6, 6, 4)) and 12*2 == 24 and -2 + 3 + 24 == 25 and -6 + 6 + 4 == 4 and 25 - 4 == 21 == det3(DZ8), 'H08 v002 ej3 Δz')
ok(2 - 2 + 3 == 3 and 1 + 4 - 3 == 2 and 4 - 4 == 0 and (2*2, 2*1, 2*5) == (4, 2, 10), 'H08 v002 ej3 comprobación y ej4')
ok(-10 - 0 == -10 and 0 - 20 == -20 and 4 + 6 == 10 and 2 - 2 == 0, 'H08 v002 A')
for k_ in [Fr(n, 7) for n in range(-30, 31)]:
    if k_ in (1, -1): continue
    ok(k_*(1/(k_ + 1)) + 1/(k_ + 1) == 1 and 1/(k_ + 1) + k_*(1/(k_ + 1)) == 1 and (k_ - 1)/((k_ - 1)*(k_ + 1)) == 1/(k_ + 1), 'H08 v002 B')
ok(11*1200 == 13200 and 11*900 == 9900 and 5400*5 == 27000 and 2*6900 == 13800 and 27000 - 13800 == 13200 and 3*6900 == 20700 and 5400*2 == 10800 and 20700 - 10800 == 9900, 'H08 v002 C')
# H08 · demostración: pasos intermedios agregados
for a, b, c, d in itertools.product(R, repeat=4):
    for e, f in ((1, 2), (-3, 5)):
        ok(a*e*d - a*b*f + a*b*f - b*e*c == a*e*d - b*e*c == e*(a*d - b*c) and c*e*d - b*c*f + a*d*f - c*e*d == a*d*f - b*c*f == f*(a*d - b*c), 'H08 v002 demostración')
# H08 v003 · lectura de cramer-vivo: la última línea da el punto de corte, y el aviso «cercano a 0» sale con |Δ| < 1
for m_ in [Fr(n, 20) for n in range(10, 61)]:
    D_ = 2*m_ - 1
    if D_: ok(2*((5*m_ - 5)/D_) + 5/D_ == 5 and ((5*m_ - 5)/D_) + m_*(5/D_) == 5 and (abs(D_) < 1) == (m_ < 1), 'H08 v003 cramer-vivo conclusión')
# H09 v002 · lectura acumulada de sis-idea, lectura de sis-vivo, ejemplos y ejercicios con todos los pasos
ok((1*4, 2*2, 4 - 4) == (4, 4, 0) and (4*4, 2*6, 16 - 12) == (16, 12, 4) and (4*4, 2*8, 16 - 16) == (16, 16, 0) and (1*8, 4*2, 8 - 8) == (8, 8, 0) and det2(1, 2, 2, 4) == 0 and det2(4, 2, 6, 4) == 4 and det2(4, 2, 8, 4) == 0 and det2(1, 4, 2, 8) == 0 and (2*1, 2*2, 2*4) == (2, 4, 8), 'H09 v002 sis-idea')
for m_ in [Fr(n, 10) for n in range(40, 61)]:
    for f_ in [Fr(n, 2) for n in range(12, 21)]:
        ok(det2(1, 2, 2, m_) == 1*m_ - 2*2 == m_ - 4 and det2(4, 2, f_, m_) == 4*m_ - 2*f_ and det2(1, 4, 2, f_) == 1*f_ - 4*2 == f_ - 8, 'H09 v002 sis-vivo determinantes')
        if m_ != 4:
            x_ = (4*m_ - 2*f_)/(m_ - 4); y_ = (f_ - 8)/(m_ - 4); ok(x_ + 2*y_ == 4 and 2*x_ + m_*y_ == f_, 'H09 v002 sis-vivo solución')
        else: ok((4*m_ - 2*f_ == 0) == (f_ == 8), 'H09 v002 sis-vivo casos con Δ = 0')
ok(det2(1, 2, 2, 6) == 2 and det2(4, 2, 10, 6) == 4 and det2(1, 4, 2, 10) == 2 and (Fr(4, 2), Fr(2, 2)) == (2, 1), 'H09 v002 sis-vivo inicio (2, 1)')
ok(3*2 - (-1)*1 == 6 - (-1) == 6 + 1 == 7 and 5*2 - (-1)*4 == 10 - (-4) == 10 + 4 == 14 and 3*4 - 5*1 == 12 - 5 == 7 and Fr(14, 7) == 2 and Fr(7, 7) == 1 and 3*2 - 1 == 6 - 1 == 5 and 2 + 2*1 == 2 + 2 == 4, 'H09 v002 ej1')
ok(2*6 - (-3)*(-4) == 12 - 12 == 0 and 1*6 - (-3)*5 == 6 - (-15) == 6 + 15 == 21 and (-2*2, -2*(-3), -2*1) == (-4, 6, -2), 'H09 v002 ej2')
ok(1*6 - (-3)*(-2) == 6 - 6 == 0 and 2*(-2) - 1*(-4) == -4 - (-4) == -4 + 4 == 0, 'H09 v002 ej3 determinantes')
for t_ in [Fr(n, 3) for n in range(-12, 13)]:
    x_ = (1 + 3*t_)/2; ok(2*x_ - 3*t_ == 1 and -4*x_ + 6*t_ == -2*(1 + 3*t_) + 6*t_ == -2 - 6*t_ + 6*t_ == -2, 'H09 v002 ej3 parámetro')
    x_ = (10 - 4*t_)/6; ok(x_ == (5 - 2*t_)/3 and 6*x_ + 4*t_ == 10 and 9*x_ + 6*t_ == 3*(5 - 2*t_) + 6*t_ == 15, 'H09 v002 A parámetro')
ok(4 - 2**2 == 0 and 4 - 2*2 == 0 and 2 - 2 == 0 and 4 - (-2)**2 == 0 and 4 - 2*(-2) == 4 - (-4) == 4 + 4 == 8, 'H09 v002 ej4 casos')
for k_ in [Fr(n, 5) for n in range(-25, 26)]:
    ok(det2(1, k_, k_, 4) == 4 - k_*k_ == (2 - k_)*(2 + k_) and det2(1, k_, 2, 4) == 4 - 2*k_ == 2*(2 - k_) and det2(1, 1, k_, 2) == 2 - k_, 'H09 v002 ej4')
    ok(det2(2, k_, k_, 8) == 16 - k_*k_ == (4 - k_)*(4 + k_) and det2(4, k_, 8, 8) == 32 - 8*k_ == 8*(4 - k_) and det2(2, 4, k_, 8) == 16 - 4*k_ == 4*(4 - k_), 'H09 v002 B')
    if k_ not in (4, -4): ok(2*(8/(4 + k_)) + k_*(4/(4 + k_)) == (16 + 4*k_)/(4 + k_) == 4 and k_*(8/(4 + k_)) + 8*(4/(4 + k_)) == (8*k_ + 32)/(4 + k_) == 8, 'H09 v002 B comprobación')
ok(16 - 4**2 == 0 and 32 - 8*4 == 0 and 16 - 4*4 == 0 and 16 - (-4)**2 == 0 and 32 - 8*(-4) == 32 - (-32) == 32 + 32 == 64, 'H09 v002 B casos')
# H10 v002 · lecturas y pasos agregados
ok((3*4, 1*2, 12 - 2) == (12, 2, 10) and det2(3, 1, 2, 4) == 10 and det2(5, 2, 3, 4) == 20 - 6 == 14, 'H10 v002 nota-idea y ej1')
for a_ in [Fr(n, 10) for n in range(-20, 41)]:
    D_ = det2(a_, 1, 2, 4); ok(D_ == a_*4 - 1*2 == 4*a_ - 2 and (D_ == 0) == (a_ == Fr(1, 2)) and (D_ < 0) == (a_ < Fr(1, 2)) and abs(D_) == (D_ if D_ > 0 else -D_), 'H10 v002 nota-vivo')
ok(det2(3, 5, 0, -1) == -3 - 0 == -3 and det2(0, 5, 0, -1) == 0 - 0 == 0 and det2(0, 3, 0, 0) == 0 and 2*(-3) - 1*0 + 0*0 == -6 - 0 + 0 == -6 == det3([[2, 1, 0], [0, 3, 5], [0, 0, -1]]), 'H10 v002 ej3')
ok(det2(1, 2, 3, 4) == 4 - 6 == -2 and (3*1, 3*2, 3*3, 3*4) == (3, 6, 9, 12) and det2(3, 6, 9, 12) == 36 - 54 == -18 == 9*(-2), 'H10 v002 ej4')
ok(det2(-2, 5, 1, 3) == -6 - 5 == -11 and det2(0, 1, 1, 0) == 0 - 1 == -1 and det2(1, 0, 0, 1) == 1 - 0 == 1 and det2(2, 1, 1, 1) == 2 - 1 == 1, 'H10 v002 A y B')
ok(1800*1400 == 2520000 == 1200*2100 and Fr(2100, 1800) == Fr(7, 6) and 2100 == 7*300 and 1800 == 6*300 and Fr(7, 6)*1800 == 7*300 == 2100 and Fr(7, 6)*1200 == 7*200 == 1400, 'H10 v002 C')
# H11 v002 · lecturas y pasos agregados
ok((1 + 0, 2*0) == (1, 0) and (0 + 1, 2*1) == (1, 2) and (1*2, 1*0, 2 - 0) == (2, 0, 2) and det2(1, 1, 0, 2) == 2 and 2 + 2 + 2 == 3*2 == 6 and Fr(6, 3) == 2 and 2*3 == 6, 'H11 v002 esc-idea')
for k_ in [Fr(n, 20) for n in range(-20, 31)]:
    ok(det2(2, 0, 0, k_) == 2*k_ - 0*0 == 2*k_ and (2*k_ == 1) == (k_ == Fr(1, 2)), 'H11 v002 esc-vivo')
ok((3*1 + 1*0, 1*1 + 2*0) == (3, 1) and (3*0 + 1*1, 1*0 + 2*1) == (1, 2) and det2(3, 1, 1, 2) == 6 - 1 == 5, 'H11 v002 ej1')
ok(det2(2, -1, 1, 1) == 2 - (-1) == 3 and 3*6 == 18 and (2*4 - 1*0, 1*4 + 1*0) == (8 - 0, 4 + 0) == (8, 4) and (2*0 - 1*3, 1*0 + 1*3) == (0 - 3, 0 + 3) == (-3, 3) and 8*3 - (-3)*4 == 24 - (-12) == 24 + 12 == 36 and Fr(36, 2) == 18, 'H11 v002 ej2')
ok(det2(1, 2, 3, 1) == 1 - 6 == -5 and 5*6 == 30 and (1*2 + 2*0, 3*2 + 1*0) == (2, 6) and (1*0 + 2*3, 3*0 + 1*3) == (6, 3) and 2*3 - 6*6 == 6 - 36 == -30, 'H11 v002 ej3')
ok(det2(2, 4, 1, 2) == 4 - 4 == 0 and all((2*x_ + 4*y_, x_ + 2*y_) == ((x_ + 2*y_)*2, (x_ + 2*y_)*1) for x_ in R for y_ in R), 'H11 v002 ej4')
ok(det2(4, 1, 2, 3) == 12 - 2 == 10 and 10*4 == 40 and 5 - 4 == 1 and 3 - 4 == -1 and 2*2 - 4 == 0 == (-2)*(-2) - 4, 'H11 v002 A y B')
ok(Fr(12, 10)*Fr(15, 10) - 0 == Fr(18, 10) and Fr(12, 10)*Fr(15, 10) - Fr(3, 10)*0 == Fr(18, 10) and Fr(18, 10)*150 == 270 and Fr(12, 10)*10 == 12 and Fr(15, 10)*15 == Fr(45, 2) and 12*Fr(45, 2) == 270, 'H11 v002 C')
# ===== Revisión general (cuarta y quinta ley), 24-nov: H01 v004, H02 v004, H03 v004, H04 v005
def _d3(m): return m[0][0]*det2(m[1][1], m[1][2], m[2][1], m[2][2]) - m[0][1]*det2(m[1][0], m[1][2], m[2][0], m[2][2]) + m[0][2]*det2(m[1][0], m[1][1], m[2][0], m[2][1])
def _sar(m):
    (a, b, c), (d, e, f), (g, h, i) = m
    return (a*e*i, b*f*g, c*d*h), (c*e*g, a*f*h, b*d*i)
_G = [Fr(n, 2) for n in range(-5, 6)]
# H01 v004 · encabezado: rectángulo menos lo que sobra, con u = (3,1), v = (1,2)
ok((3 + 1)*(1 + 2) == 4*3 == 12 and 2*(1*1) == 2 and 2*Fr(3*1, 2) == 3 and 2*Fr(1*2, 2) == 2 and 12 - 2 - 3 - 2 == 5 and 3*2 == 6 and 1*1 == 1 and 6 - 1 == 5 == det2(3, 1, 1, 2), 'H01 v004 encabezado')
for a_, b_, c_, d_ in itertools.product(_G[::2], repeat=4):
    ok((a_ + b_)*(c_ + d_) == a_*c_ + a_*d_ + b_*c_ + b_*d_ and 2*b_*c_ + 2*a_*c_/2 + 2*b_*d_/2 == 2*b_*c_ + a_*c_ + b_*d_ and a_*c_ + a_*d_ + b_*c_ + b_*d_ - (2*b_*c_ + a_*c_ + b_*d_) == a_*d_ + b_*c_ - 2*b_*c_ == a_*d_ - b_*c_, 'H01 v004 lo mismo, escrito')
    ok((a_*a_ + c_*c_)*(b_*b_ + d_*d_) == a_*a_*b_*b_ + a_*a_*d_*d_ + b_*b_*c_*c_ + c_*c_*d_*d_ and (a_*b_ + c_*d_)**2 == a_*a_*b_*b_ + 2*a_*b_*c_*d_ + c_*c_*d_*d_ and (a_*a_ + c_*c_)*(b_*b_ + d_*d_) - (a_*b_ + c_*d_)**2 == a_*a_*d_*d_ - 2*a_*b_*c_*d_ + b_*b_*c_*c_ == (a_*d_ - b_*c_)**2, 'H01 v004 k2 con letras')
ok(3**2 + 1**2 == 9 + 1 == 10 and 1**2 + 2**2 == 1 + 4 == 5 and 3*1 + 1*2 == 3 + 2 == 5 and 10*5 - 5**2 == 50 - 25 == 25 == 5*5 and abs(3*2 - 1*1) == 5, 'H01 v004 k2 con números')
ok(Fr(3, 2)*6 == 9 and Fr(3, 2)*4 == 6 and 6*6 == 36 == 9*4 and 36 - 36 == 0, 'H01 v004 k3 y ej3')
ok(all(a_*(k_*c_) - (k_*a_)*c_ == 0 for a_ in _G for c_ in _G for k_ in _G), 'H01 v004 k3 ida')
ok(all(x_*(x_ - 1) == x_*x_ - x_ and (x_ - 3)*(x_ + 2) == x_*x_ - x_ - 6 for x_ in _G) and -3*2 == -6 and -3 + 2 == -1 and 2*3 == 6, 'H01 v004 ej4')
ok(4*9 == 36 == 6*6 == (-6)*(-6) and Fr(3, 2)*4 == 6 and Fr(3, 2)*6 == 9 and -Fr(3, 2)*4 == -6 and -Fr(3, 2)*(-6) == 9 and 30*40 == 1200 and 10*10 == 100 and 1200 - 100 == 1100, 'H01 v004 B y C')
# H02 v004 · encabezado y recuadros
_M = [[1, 2, 3], [0, 4, 5], [1, 0, 6]]
ok(det2(4, 5, 0, 6) == 4*6 - 5*0 == 24 - 0 == 24 and det2(0, 5, 1, 6) == 0*6 - 5*1 == 0 - 5 == -5 and det2(0, 4, 1, 0) == 0*0 - 4*1 == 0 - 4 == -4 and (1*24, -2*(-5), 3*(-4)) == (24, 10, -12) and 24 + 10 - 12 == 22 == _d3(_M), 'H02 v004 encabezado')
ok(_sar(_M) == ((24, 10, 0), (12, 0, 0)) and 24 + 10 + 0 == 34 and 12 + 0 + 0 == 12 and 34 - 12 == 22, 'H02 v004 k2 comprobación (y H03 v004 encabezado)')
for m_ in itertools.product((-2, -1, 0, 1, 3), repeat=9):
    if sum(m_) % 7: continue
    a, b, c, d, e, f, g, h, i = m_
    ok(a*(e*i - f*h) == a*e*i - a*f*h and -b*(d*i - f*g) == -b*d*i + b*f*g and c*(d*h - e*g) == c*d*h - c*e*g and _d3([[a, b, c], [d, e, f], [g, h, i]]) == a*e*i + b*f*g + c*d*h - c*e*g - a*f*h - b*d*i, 'H02/H03 v004 seis productos')
    ok(_d3([[d, e, f], [a, b, c], [g, h, i]]) == d*b*i + e*c*g + f*a*h - f*b*g - d*c*h - e*a*i == -(a*e*i + b*f*g + c*d*h - c*e*g - a*f*h - b*d*i), 'H04 v005 k3 intercambio')
ok(det2(2, 1, 0, 2) == 2*2 - 1*0 == 4, 'H02 v004 área de la base')
ok(all(x_*(x_ - 1) - 2 == x_*x_ - x_ - 2 == (x_ - 2)*(x_ + 1) for x_ in _G) and -2*1 == -2 and -2 + 1 == -1 and 2*(2 - 1) - 2 == 2*1 - 2 == 0 and (-1)*(-1 - 1) - 2 == (-1)*(-2) - 2 == 2 - 2 == 0, 'H02 v004 ej4')
ok(det2(5, 6, 8, 9) == 45 - 48 == -3 and det2(4, 6, 7, 9) == 36 - 42 == -6 and det2(4, 5, 7, 8) == 32 - 35 == -3 and 1*(-3) - 2*(-6) + 3*(-3) == -3 + 12 - 9 == 0, 'H02 v004 B')
ok(det2(30, 5, 0, 20) == 30*20 - 5*0 == 600 and 40*600 == 24000 and det2(0, 5, 0, 20) == 0 and det2(0, 30, 0, 0) == 0 and _d3([[40, 10, 5], [0, 30, 5], [0, 0, 20]]) == 24000 and Fr(24000, 1000) == 24, 'H02 v004 C')
# H03 v004 · encabezado, k2 con números y k3 con filas
ok((1*4*6, 2*5*1, 3*0*0) == (24, 10, 0) and (1*4*3, 0*5*1, 6*0*2) == (12, 0, 0), 'H03 v004 encabezado: productos')
ok(1*(4*6 - 5*0) - 2*(0*6 - 5*1) + 3*(0*0 - 4*1) == 22 and (1*4*6 - 1*5*0, -2*0*6 + 2*5*1, 3*0*0 - 3*4*1) == (24 - 0, -0 + 10, 0 - 12) and 24 + 10 + 0 - 12 - 0 - 0 == 22, 'H03 v004 k2 con números')
ok((1*4*6, 0*0*3, 1*2*5) == (24, 0, 10) and (1*4*3, 1*0*5, 0*2*6) == (12, 0, 0) and 24 + 0 + 10 == 34 and 34 - 12 == 22, 'H03 v004 k3 con filas')
# H04 v005 · encabezado y recuadro k2 con números
ok(det2(2, 1, 1, 2) == 2*2 - 1*1 == 4 - 1 == 3 and det2(1, 2, 2, 1) == 1*1 - 2*2 == 1 - 4 == -3 and det2(10, 5, 1, 2) == 10*2 - 5*1 == 20 - 5 == 15 == 5*3 and (2 + 4*1, 1 + 4*2) == (6, 9) and det2(6, 9, 1, 2) == 6*2 - 9*1 == 12 - 9 == 3, 'H04 v005 encabezado')
ok(det2(2, 1, 2, 1) == 2*1 - 1*2 == 0 and det2(0, 0, 1, 2) == 0 and det2(2, 1, 6, 3) == 2*3 - 1*6 == 6 - 6 == 0 and (3*2, 3*1) == (6, 3) and det2(5, 5, 1, 2) == 5*2 - 5*1 == 10 - 5 == 5 and det2(3, 4, 1, 2) == 3*2 - 4*1 == 2 and 3 + 2 == 5 and det2(2, 1, 0, 2) == 4 - 0 == 4 == 2*2 and det2(10, 5, 5, 10) == 100 - 25 == 75 == 5**2*3 == 25*3, 'H04 v005 k2 con números')
for a_, b_, c_, d_ in itertools.product(_G[::2], repeat=4):
    for k_ in (Fr(-3), Fr(0), Fr(1, 2), Fr(5)):
        ok(det2(c_, d_, a_, b_) == c_*b_ - d_*a_ == b_*c_ - a_*d_ == -(a_*d_ - b_*c_) and det2(a_, b_, a_, b_) == 0 and det2(k_*a_, k_*b_, c_, d_) == k_*a_*d_ - k_*b_*c_ == k_*(a_*d_ - b_*c_) == det2(a_, b_, k_*c_, k_*d_) and det2(0, 0, c_, d_) == 0 and det2(a_, b_, k_*a_, k_*b_) == 0 and det2(a_ + k_*c_, b_ + k_*d_, c_, d_) == det2(a_, b_, c_, d_) + det2(k_*c_, k_*d_, c_, d_) == det2(a_, b_, c_, d_) and det2(k_*a_, k_*b_, k_*c_, k_*d_) == k_*k_*a_*d_ - k_*k_*b_*c_ == k_**2*(a_*d_ - b_*c_), 'H04 v005 k2 con letras')
        ok(det2(a_ + k_, b_ + 2*k_, c_, d_) == (a_ + k_)*d_ - (b_ + 2*k_)*c_ == a_*d_ + k_*d_ - b_*c_ - 2*k_*c_ == (a_*d_ - b_*c_) + (k_*d_ - 2*k_*c_) == det2(a_, b_, c_, d_) + det2(k_, 2*k_, c_, d_), 'H04 v005 propiedad 6')
ok(det2(2, 3, 0, 6) == 2*6 - 3*0 == 12 and det2(1, 3, 1, 6) == 1*6 - 3*1 == 3 and det2(1, 2, 1, 0) == 1*0 - 2*1 == -2 and 0*12 - 4*3 + 5*(-2) == 0 - 12 - 10 == -22 == _d3([[0, 4, 5], [1, 2, 3], [1, 0, 6]]) == -_d3(_M), 'H04 v005 k3 con números')
# ===== Revisión general (cuarta y quinta ley), 24-nov 18 h UTC: H05 v004, H06 v004, H07 v004, H08 v004, H09 v003
def _tr(m): return [list(r) for r in zip(*m)]
def _mul(A, B): return [[sum(A[r][k]*B[k][c] for k in range(len(B))) for c in range(len(B[0]))] for r in range(len(A))]
def _dd(m): return det2(m[0][0], m[0][1], m[1][0], m[1][1])
# H05 v004 · encabezado, k1, k2, k3, ejemplos 2 y 4, ejercicio B
ok(_tr([[3, 5], [2, 4]]) == [[3, 2], [5, 4]] and 3*4 - 5*2 == 12 - 10 == 2 and 3*4 - 2*5 == 12 - 10 == 2 and 5*2 == 2*5 == 10 and _tr([[3, 2], [5, 4]]) == [[3, 5], [2, 4]], 'H05 v004 encabezado y k1')
_MT = _tr(_M)
ok(_MT == [[1, 0, 1], [2, 4, 0], [3, 5, 6]] and _M[1][2] == 5 == _MT[2][1] and (_M[0][0], _M[1][1], _M[2][2]) == (1, 4, 6), 'H05 v004 k1 con números')
ok(_sar(_M) == ((1*4*6, 2*5*1, 3*0*0), (3*4*1, 1*5*0, 2*0*6)) == ((24, 10, 0), (12, 0, 0)) and _sar(_MT) == ((1*4*6, 0*0*3, 1*2*5), (1*4*3, 1*0*5, 0*2*6)) == ((24, 0, 10), (12, 0, 0)) and (24 + 10 + 0) - (12 + 0 + 0) == 34 - 12 == 22 == (24 + 0 + 10) - (12 + 0 + 0) == _d3(_M) == _d3(_MT), 'H05 v004 k2 con números y ej2')
for m_ in itertools.product((-2, -1, 0, 1, 3), repeat=9):
    if sum(m_) % 7: continue
    a, b, c, d, e, f, g, h, i = m_
    ok(_d3(_tr([[a, b, c], [d, e, f], [g, h, i]])) == a*e*i + d*h*c + g*b*f - c*e*g - f*h*a - i*b*d == a*e*i + c*d*h + b*f*g - c*e*g - a*f*h - b*d*i == _d3([[a, b, c], [d, e, f], [g, h, i]]), 'H05 v004 k2 con letras')
ok(all(a_*d_ - c_*b_ == a_*d_ - b_*c_ and det2(b_, a_, d_, c_) == -det2(a_, b_, c_, d_) for a_ in _G for b_ in _G for c_ in _G[::2] for d_ in _G[::2]) and det2(5, 3, 4, 2) == 5*2 - 3*4 == 10 - 12 == -2, 'H05 v004 segundo orden y k3')
ok(all(2*2 - b_*1 == 4 - b_ == 2*2 - 1*b_ for b_ in _G) and (-1)*(-1) == 1 and 1*(-1) == -1 and 2*2*2 == 8 and 8*7 == 56, 'H05 v004 k3 vivo, ej4 y B')
# H06 v004 · encabezado, k1, k2, k3, ejemplo 3, ejercicio B
_A6, _B6 = [[1, 2], [3, 4]], [[2, 0], [1, 3]]
ok((1*2 + 2*1, 1*0 + 2*3, 3*2 + 4*1, 3*0 + 4*3) == (2 + 2, 0 + 6, 6 + 4, 0 + 12) == (4, 6, 10, 12) and _mul(_A6, _B6) == [[4, 6], [10, 12]] and _dd(_A6) == 1*4 - 2*3 == 4 - 6 == -2 and _dd(_B6) == 2*3 - 0*1 == 6 and _dd(_mul(_A6, _B6)) == 4*12 - 6*10 == 48 - 60 == -12 == (-2)*6, 'H06 v004 encabezado')
ok(_mul([[1, -1], [1, 1]], [[2], [0]]) == [[1*2 + (-1)*0], [1*2 + 1*0]] == [[2], [2]] and _mul([[1, -1], [1, 1]], [[1], [1]]) == [[1*1 + (-1)*1], [1*1 + 1*1]] == [[0], [2]], 'H06 v004 k1 columnas')
for a, b, c, d, e, f, g, h in itertools.product((-2, 0, 1, 3), repeat=8):
    ok((a*e + b*g)*(c*f + d*h) == a*e*c*f + a*e*d*h + b*g*c*f + b*g*d*h and (a*f + b*h)*(c*e + d*g) == a*f*c*e + a*f*d*g + b*h*c*e + b*h*d*g and _dd(_mul([[a, b], [c, d]], [[e, f], [g, h]])) == a*d*e*h + b*c*f*g - a*d*f*g - b*c*e*h == a*d*e*h - a*d*f*g - b*c*e*h + b*c*f*g == a*d*(e*h - f*g) - b*c*(e*h - f*g) == (a*d - b*c)*(e*h - f*g), 'H06 v004 k2 con letras')
ok((1*4 - 2*3)*(2*3 - 0*1) == (4 - 6)*(6 - 0) == (-2)*6 == -12 and det2(1, 0, 0, 1) == 1*1 - 0*0 == 1 and all(1*k_ - 1*0 == k_ for k_ in _G) and 22*12 == 22*10 + 22*2 == 220 + 44 == 264 and 3*3 == 9 and 9*(-2) == -18, 'H06 v004 comprobación, k3, ej3 y B')
# H07 v004 · encabezado, k1, k2, k3, ejemplos 1 y 3
_M7 = [[2, -1, 0], [3, 1, -2], [-1, 4, 5]]
ok(_M7[1] == [3, 1, -2] and [r[2] for r in _M7] == [0, -2, 5] and _M7[1][2] == -2 and _M7[2][1] == 4 and 2*2 == 4 and 3*3 == 9 and det2(3, 5, 4, 6) == 3*6 - 5*4 == 18 - 20 == -2 and (1 + 3, 2 + 2, 3 + 1) == (4, 4, 4), 'H07 v004 encabezado, k1 y k2')
ok((-1)**2 == (-1)*(-1) == 1 and (-1)**3 == (-1)*(-1)*(-1) == 1*(-1) == -1 and [['+' if (i_ + j_) % 2 == 0 else '-' for j_ in (1, 2, 3)] for i_ in (1, 2, 3)] == [['+', '-', '+'], ['-', '+', '-'], ['+', '-', '+']] and [[i_ + j_ for j_ in (1, 2, 3)] for i_ in (1, 2, 3)] == [[2, 3, 4], [3, 4, 5], [4, 5, 6]], 'H07 v004 k3 signos')
ok(_sar([[1, 2, 3], [2, 4, 6], [3, 6, 9]]) == ((1*4*9, 2*6*3, 3*2*6), (3*4*3, 1*6*6, 2*2*9)) == ((36, 36, 36), (36, 36, 36)) and 36 + 36 + 36 == 108 and 108 - 108 == 0, 'H07 v004 ej3 Sarrus')
# H08 v004 · encabezado, demostración, k3, ejercicio B
ok((2*3 - 1*1, 5*3 - 5*1) == (6 - 1, 15 - 5) == (5, 10) and Fr(10, 5) == 2 and det2(2, 1, 1, 3) == 5 and det2(5, 1, 5, 3) == 5*3 - 1*5 == 10 and (3*2 - 1*1, 5*2 - 5*1) == (5, 5) and Fr(5, 5) == 1 and det2(2, 5, 1, 5) == 2*5 - 5*1 == 5 and 2*2 + 1*1 == 4 + 1 == 5 and 1*2 + 3*1 == 2 + 3 == 5, 'H08 v004 encabezado')
for a_, b_, c_, d_, e_, f_ in itertools.product(_G[::3], repeat=6):
    D_ = a_*d_ - b_*c_
    if D_ == 0: continue
    x_, y_ = (e_*d_ - b_*f_)/D_, (a_*f_ - e_*c_)/D_
    ok(a_*x_ + b_*y_ == (a_*(e_*d_ - b_*f_) + b_*(a_*f_ - e_*c_))/D_ == (a_*e_*d_ - b_*e_*c_)/D_ == e_*(a_*d_ - b_*c_)/D_ == e_ and c_*x_ + d_*y_ == (c_*(e_*d_ - b_*f_) + d_*(a_*f_ - e_*c_))/D_ == (a_*d_*f_ - b_*c_*f_)/D_ == f_*(a_*d_ - b_*c_)/D_ == f_, 'H08 v004 demostración')
ok(all(det2(2, 1, 1, m_) == 2*m_ - 1 for m_ in _G) and 2*Fr(1, 2) - 1 == 1 - 1 == 0 and all((k_ - 1)*(k_ + 1) == k_*k_ + k_ - k_ - 1 == k_*k_ - 1 for k_ in _G), 'H08 v004 k3 y B')
# H09 v003 · encabezado, demostración, k3, ejemplo 4, ejercicio B
ok(2 + 2*1 == 4 and 3*2 - 1 == 6 - 1 == 5 and det2(1, 2, 3, -1) == 1*(-1) - 2*3 == -1 - 6 == -7 and det2(1, 2, 2, 4) == 1*4 - 2*2 == 0 and det2(4, 2, 6, 4) == 4*4 - 2*6 == 16 - 12 == 4 and det2(4, 2, 8, 4) == 4*4 - 2*8 == 16 - 16 == 0 and det2(1, 4, 2, 8) == 1*8 - 4*2 == 8 - 8 == 0 and (4 + 2*0, 2 + 2*1, 0 + 2*2) == (4, 4, 4) and (2*1, 2*2, 2*4) == (2, 4, 8), 'H09 v003 encabezado')
ok(Fr(2*2, 1) == 4 and Fr(4*2, 1) == 8 and [(4 - 2*t_, t_) for t_ in (0, 1, 2)] == [(4, 0), (2, 1), (0, 2)] and all(x_ + 2*t_ == 4 and 2*x_ + 4*t_ == 8 for t_ in _G for x_ in [4 - 2*t_]), 'H09 v003 caso 3 con números')
ok(all(det2(1, 2, 2, m_) == m_ - 4 and (2 - m_)*(2 + m_) == 4 + 2*m_ - m_*2 - m_*m_ == 4 - m_*m_ and (4 - m_)*(4 + m_) == 16 + 4*m_ - m_*4 - m_*m_ == 16 - m_*m_ for m_ in _G), 'H09 v003 k3, ej4 y B')
for cols_ in ([(1, 2, 3), (1, 1, 1), (1, 1, 1)], [(1, 1, 1), (1, 2, 3), (1, 1, 1)], [(1, 1, 1), (1, 1, 1), (1, 2, 3)], [(1, 1, 1)]*3):
    ok(_d3(_tr([list(c_) for c_ in cols_])) == 0, 'H09 v003 k3 cuatro determinantes en cero')
# H10 v003 · encabezado, k1, k2, k3, ejemplo 4 (revisión general, 24-nov)
ok(3*4 == 12 and 1*2 == 2 and 12 - 2 == 10 and det2(3, 1, 2, 4) == 3*4 - 1*2 == 10 and det2(1, 4, 2, 3) == 1*3 - 4*2 == 3 - 8 == -5 and abs(-5) == 5, 'H10 v003 encabezado, k1 y k2')
ok(all(det2(a_, 1, 2, 4) == a_*4 - 1*2 == 4*a_ - 2 for a_ in _G) and 4*3 - 2 == 12 - 2 == 10 and 4*Fr(1, 2) - 2 == 2 - 2 == 0 and (2*Fr(1, 2), 2*2) == (1, 4) and 4*(-1) - 2 == -4 - 2 == -6 and abs(-6) == 6, 'H10 v003 k3 con a = 3, 0,5 y -1')
ok(3**2 == 3*3 == 9 and 9*(-2) == -18 and det2(3, 6, 9, 12) == -18, 'H10 v003 ej4')
# H11 v003 · encabezado, k1, k2 (demostración y comprobación), k3, ejercicio B
_A11 = [[1, 1], [0, 2]]
def _T11(A, p): return (A[0][0]*p[0] + A[0][1]*p[1], A[1][0]*p[0] + A[1][1]*p[1])
ok([_T11(_A11, p) for p in ((0, 0), (1, 0), (0, 1), (1, 1))] == [(1*0 + 1*0, 0*0 + 2*0), (1*1 + 1*0, 0*1 + 2*0), (1*0 + 1*1, 0*0 + 2*1), (1*1 + 1*1, 0*1 + 2*1)] == [(0, 0), (1, 0), (1, 2), (2, 2)] and 1*2 == 2 and det2(1, 1, 0, 2) == 1*2 - 1*0 == 2 - 0 == 2, 'H11 v003 encabezado caso 1')
ok(all(_T11([[3, 0], [0, 2]], (x_, y_)) == (3*x_, 2*y_) for x_ in _G for y_ in _G) and 3*2 == 6 and det2(3, 0, 0, 2) == 3*2 - 0*0 == 6 and abs(1*2 - 1*0) == 2, 'H11 v003 encabezado caso 2 y k1')
for a_, b_, c_, d_ in itertools.product((-2, 0, 1, 3), repeat=4):
    A_ = [[a_, b_], [c_, d_]]
    for x1, y1, x2, y2, s_ in itertools.product((-1, 0, 2), (-3, 1), (0, 2), (-1, 4), (-2, Fr(1, 2), 3)):
        ok(_T11(A_, (x1 + x2, y1 + y2)) == (a_*x1 + a_*x2 + b_*y1 + b_*y2, c_*x1 + c_*x2 + d_*y1 + d_*y2) == ((a_*x1 + b_*y1) + (a_*x2 + b_*y2), (c_*x1 + d_*y1) + (c_*x2 + d_*y2)) and _T11(A_, (s_*x1, s_*y1)) == (s_*(a_*x1 + b_*y1), s_*(c_*x1 + d_*y1)), 'H11 v003 demostración pasos 1 y 2')
        Tu, Tv = _T11(A_, (x1, y1)), _T11(A_, (x2, y2))
        ok(det2(Tu[0], Tv[0], Tu[1], Tv[1]) == det2(a_, b_, c_, d_)*det2(x1, x2, y1, y2), 'H11 v003 demostración pasos 6 y 7')
ok(det2(2, 1, 0, 3) == 2*3 - 1*0 == 6 and _T11(_A11, (2, 0)) == (1*2 + 1*0, 0*2 + 2*0) == (2, 0) and _T11(_A11, (1, 3)) == (1*1 + 1*3, 0*1 + 2*3) == (1 + 3, 0 + 6) == (4, 6) and det2(2, 4, 0, 6) == 2*6 - 4*0 == 12 and 2*6 == 12, 'H11 v003 comprobación con números')
ok(all(det2(2, 0, 0, k_) == 2*k_ - 0*0 == 2*k_ for k_ in _G) and 2*Fr(1, 2) == 1 and 2*0 == 0 and 2*(-1) == -2 and abs(-2) == 2, 'H11 v003 k3')
ok(1 + 4 == 5 and -1 + 4 == 3 and abs(2.24**2 - 5) < 0.02 and abs(1.73**2 - 3) < 0.01 and 2*2 == 4 == (-2)*(-2) and 2*2 - 1*4 == 0, 'H11 v003 ejercicio B')
# >>> H01 v007 · control del prompt maestro (1-dic): encabezado por operaciones, segundo caso, diagonales, base y altura (θ agudo y obtuso), ejemplos y ejercicios
ok(3 + 1 == 4 and 1 + 2 == 3 and 4*3 == 12 and 1*1 == 1 and 2*1 == 2 and Fr(3*1, 2) == Fr(3, 2) and 2*Fr(3, 2) == 3 and Fr(1*2, 2) == 1 and 2 + 3 + 2 == 7 and 12 - 7 == 5 == det2(3, 1, 1, 2), 'H01 v007 encabezado, una operación por línea')
ok(4 + 1 == 5 and 1 + 2 == 3 and 5*3 == 15 and 1*1 == 1 and 2*1 == 2 and Fr(4*1, 2) == Fr(4, 2) == 2 and 2*2 == 4 and Fr(1*2, 2) == 1 and 2 + 4 + 2 == 8 and 15 - 8 == 7 == det2(4, 1, 1, 2) and 4*2 == 8 and 8 - 1 == 7, 'H01 v007 encabezado, segundo caso (4, 1; 1, 2)')
ok(all((x_ + p_)*(x_ + q_) == x_*x_ + x_*q_ + p_*x_ + p_*q_ for x_ in range(-3, 4) for p_ in range(-3, 4) for q_ in range(-3, 4)) and all((k_ - 6)*(k_ + 6) == k_*k_ + k_*6 - 6*k_ - 36 for k_ in range(-9, 10)) and 3*Fr(-7, 10) == Fr(-21, 10), 'H01 v007 tercera vuelta: desarrollos del ejemplo 4 y del ejercicio B')
ok(3*4 == 12 and 5*2 == 10 and 12 - 10 == 2 == det2(3, 5, 2, 4), 'H01 v007 escena det2-diag')
def _area2(u, v):
    """(|u|^2, |v|^2, u·v, cos^2 θ, h^2, Área^2) exactos; h = |v| sen θ, sen^2 = 1 - cos^2"""
    uu, vv, uv = u[0]**2 + u[1]**2, v[0]**2 + v[1]**2, u[0]*v[0] + u[1]*v[1]
    c2 = Fr(uv*uv, uu*vv); h2 = vv*(1 - c2); return uu, vv, uv, c2, h2, uu*h2
_r = _area2((3, 1), (1, 2))
ok(_r == (10, 5, 5, Fr(1, 2), Fr(5, 2), 25) and 9 + 1 == 10 and 1 + 4 == 5 and 3*1 + 1*2 == 3 + 2 == 5 and 10*5 == 50 == 25*2 and Fr(5, 2) == Fr(25, 10) and 10*Fr(5, 2) == 25 == 5*5 and abs(det2(3, 1, 1, 2)) == abs(6 - 1) == 5, 'H01 v007 caso θ agudo: cos²θ = 1/2, h² = 2,5, Área = 5')
_r = _area2((3, 1), (-2, 1))
ok(_r == (10, 5, -5, Fr(1, 2), Fr(5, 2), 25) and (-2)**2 + 1 == 4 + 1 == 5 and 3*(-2) + 1*1 == -6 + 1 == -5 and 180 - 135 == 45 and abs(det2(3, -2, 1, 1)) == abs(3*1 - (-2)*1) == abs(3 + 2) == 5, 'H01 v007 caso θ obtuso: cos θ < 0, cos²θ = 1/2, Área = 5')
import math as _m
ok(abs(_m.degrees(_m.acos(5/_m.sqrt(50))) - 45) < 1e-9 and abs(_m.degrees(_m.acos(-5/_m.sqrt(50))) - 135) < 1e-9 and abs(_m.sin(_m.radians(45)) - 1/_m.sqrt(2)) < 1e-12 and round(_m.sqrt(10), 2) == 3.16 and round(_m.sqrt(2.5), 2) == 1.58, 'H01 v007 ángulos 45° y 135°, y redondeos (coma flotante: no exacto)')
# pie de la altura en la figura: P = ((u·v)/|u|²) u; el triángulo O, P, punta de v es rectángulo en P
for _v in ((1, 2), (-2, 1)):
    _k = Fr(3*_v[0] + 1*_v[1], 10); _P = (_k*3, _k*1); ok((_v[0] - _P[0])*3 + (_v[1] - _P[1])*1 == 0 and (_v[0] - _P[0])**2 + (_v[1] - _P[1])**2 == Fr(5, 2), 'H01 v007 pie de la altura y h² = 2,5')
ok(10*5 - 5**2 == 50 - 25 == 25, 'H01 v007 método con números')
for _p, _q in itertools.product(range(-3, 4), repeat=2):
    ok((_p + _q)**2 == _p*_p + _p*_q + _q*_p + _q*_q == _p*_p + 2*_p*_q + _q*_q and (_p - _q)**2 == _p*_p - 2*_p*_q + _q*_q, 'H01 v007 cuadrado de binomio')
    ok(all((x_ + _p)*(x_ + _q) == x_*x_ + (_p + _q)*x_ + _p*_q for x_ in range(-4, 5)), 'H01 v007 (x + p)(x + q)')
ok(all((x_ - 3)*(x_ + 2) == x_*x_ + 2*x_ - 3*x_ - 6 == x_*x_ - x_ - 6 and (x_ - 6)*(x_ + 6) == x_*x_ + 6*x_ - 6*x_ - 36 == x_*x_ - 36 for x_ in range(-9, 10)) and -3 + 2 == -1 and -3*2 == -6, 'H01 v007 ej4 y B: factorizaciones')
ok([x_ for x_ in range(-50, 51) if det2(x_, 2, 3, x_ - 1) == 0] == [-2, 3] and [k_ for k_ in range(-50, 51) if det2(k_, 4, 9, k_) == 0] == [-6, 6], 'H01 v007 ej4 y B: no hay otras raíces enteras (y un polinomio de grado 2 tiene a lo más 2)')
ok(det2(3, 2, 3, 2) == 3*2 - 2*3 == 6 - 6 == 0 and det2(-2, 2, 3, -3) == (-2)*(-3) - 2*3 == 6 - 6 == 0 and 3 - 1 == 2 and -2 - 1 == -3, 'H01 v007 ej4 comprobaciones')
ok(Fr(9, 6) == Fr(3, 2) and Fr(3, 2)*6 == Fr(18, 2) == 9 and Fr(3, 2)*4 == Fr(12, 2) == 6 and Fr(6, 4) == Fr(3, 2) and Fr(-6, 4) == -Fr(3, 2) and -Fr(3, 2)*4 == -Fr(12, 2) == -6 and -Fr(3, 2)*(-6) == Fr(18, 2) == 9, 'H01 v007 ej3 y B: múltiplos')
ok(20 - (-6) == 20 + 6 == 26 and (30 + 10, 10 + 40) == (40, 50) and 30*40 == 1200 and 10*10 == 100 and 1200 - 100 == 1100 and 1*4 - 2*3 == 4 - 6 == -2, 'H01 v007 A, C y error frecuente')
for a_, c_, k_ in itertools.product((-2, 0, 1, 3), (-1, 0, 2), (Fr(-3, 2), 0, 2)):
    ok(det2(a_, k_*a_, c_, k_*c_) == 0, 'H01 v007 k3 ida: columna múltiplo ⇒ determinante 0')
for a_, b_, c_, d_ in itertools.product(range(-3, 4), repeat=4):
    if det2(a_, b_, c_, d_) == 0:
        if a_ != 0: k_ = Fr(b_, a_); ok((k_*a_, k_*c_) == (b_, d_), 'H01 v007 k3 vuelta, caso a ≠ 0')
        elif c_ != 0: k_ = Fr(d_, c_); ok(b_ == 0 and (k_*0, k_*c_) == (b_, d_), 'H01 v007 k3 vuelta, caso a = 0, c ≠ 0')
        else: ok((0*b_, 0*d_) == (a_, c_), 'H01 v007 k3 vuelta, caso a = c = 0')
_h01 = open(__file__.replace('qa/rigor/verificar_lote_28.py', 'taller/src/l28/partes/01.art.html'), encoding='utf-8').read()
ok('AL-L28-H01 · v011 · Pendiente de APR' in _h01 and _h01.count('data-scene=') == 8, 'H01 v011 pie y ocho animaciones (v011, 2-dic: correcciones de las tres revisiones de v010; el área en dos animaciones); antes: (v010, 2-dic: correcciones de las tres revisiones de v009; v009: las cinco de v008 rehechas por la regla H17 y dos nuevas; el detalle está en qa/rigor/verificar_lote_28_h01.py)')
ok(3*Fr(-7, 10) - Fr(-21, 10)*1 == 0 and 3*Fr(7, 10) - Fr(21, 10)*1 == 0 and (Fr(21, 10), Fr(7, 10)) == (Fr(7, 10)*3, Fr(7, 10)*1), 'H01 v007 det2-vivo: detenciones en (−2,1; −0,7) y (2,1; 0,7), determinante 0')
for _p, _q in itertools.product(range(-3, 4), repeat=2): ok((_p*_q)**2 == _p*_p*_q*_q and (_p - _q)*(_p - _q) == _p*_p - _p*_q - _q*_p + _q*_q, 'H01 v007 (pq)² y (p − q)²')
for _b, _d, k_ in itertools.product((-2, 0, 3), (-1, 0, 2), (Fr(-1, 2), 0, 3)): ok(det2(k_*_b, _b, k_*_d, _d) == 0, 'H01 v007 k3 ida con u = k v')
import re as _re
for _m in _re.finditer(r'\\\[(.*?)\\\]|\\\((.*?)\\\)', _h01, _re.S):
    _b = _m.group(1) or _m.group(2) or ''; _n = 0; _bad = False
    for _ch in _b:
        _n += (_ch == '{') - (_ch == '}'); _bad = _bad or _n < 0
    ok(_n == 0 and not _bad and _b.count('\\begin{') == _b.count('\\end{') and _b.count('\\left') == _b.count('\\right'), 'H01 v008 fórmula con llaves o entornos sin cerrar: ' + _b[:60])
# <<< H01 v007
# >>> H01 v008 · casos especiales de la altura (θ = 90°, 0°, 180° y flecha nula) y líneas separadas de una operación
def _caso(v):
    return (3*v[0] + 1*v[1], v[0]**2 + v[1]**2, det2(3, v[0], 1, v[1]))
ok(_caso((-1, 3)) == (0, 10, 10) and 3*(-1) == -3 and 1*3 == 3 and -3 + 3 == 0 and (-1)**2 == 1 and 3**2 == 9 and 1 + 9 == 10 and 3*3 == 9 and (-1)*1 == -1 and 9 - (-1) == 9 + 1 == 10 and abs(10) == 10 and 10*10 == 10**2, 'H01 v008 caso θ = 90°: u·v = 0, |v|² = 10, Área² = 10·10 = 100, ad − bc = 10')
ok(_caso((6, 2)) == (20, 40, 0) and 3*6 == 18 and 1*2 == 2 and 18 + 2 == 20 and 6*6 == 36 and 2*2 == 4 and 36 + 4 == 40 and 10*40 == 400 == 20*20 and Fr(20, 20) == 1 and Fr(20**2, 10*40) == 1 and 3*2 == 6 and 6*1 == 6 and 6 - 6 == 0 and (2*3, 2*1) == (6, 2), 'H01 v008 caso θ = 0°: cos θ = 1, ad − bc = 0, v = 2u')
ok(_caso((-3, -1)) == (-10, 10, 0) and 3*(-3) == -9 and 1*(-1) == -1 and -9 + (-1) == -10 and (-3)*(-3) == 9 and (-1)*(-1) == 1 and 9 + 1 == 10 and Fr(-10, 10) == -1 and 3*(-1) == -3 and (-3)*1 == -3 and -3 - (-3) == -3 + 3 == 0 and ((-1)*3, (-1)*1) == (-3, -1), 'H01 v008 caso θ = 180°: cos θ = −1, ad − bc = 0, v = (−1)·u')
ok(_caso((0, 0)) == (0, 0, 0) and 3*0 == 0 and 0*1 == 0 and 0 - 0 == 0, 'H01 v008 flecha nula: ad − bc = 0')
for _v in ((-1, 3), (6, 2), (-3, -1), (0, 0)): ok(10*(_v[0]**2 + _v[1]**2) - (3*_v[0] + _v[1])**2 == det2(3, _v[0], 1, _v[1])**2, 'H01 v008 casos especiales: Área² = |u|²|v|² − (u·v)² = (ad − bc)²')
ok(Fr(1*2, 2) == Fr(2, 2) == 1 and Fr(4*1, 2) == Fr(4, 2) == 2 and Fr(3*1, 2) == Fr(3, 2) and 3*2 == 6 and 1*1 == 1 and 6 - 1 == 5 and abs(6 - 1*1) == abs(6 - 1) == abs(5) == 5 and abs(3 - (-2)*1) == abs(3 - (-2)) == abs(3 + 2) == 5, 'H01 v008 encabezado y comprobaciones, línea por línea')
ok(6*6 - 9*4 == 36 - 9*4 == 36 - 36 == 0 and Fr(9, 6) == Fr(3, 2) and Fr(3*6, 2) == Fr(18, 2) == 9 and Fr(3*4, 2) == Fr(12, 2) == 6 and -Fr(3*4, 2) == -Fr(12, 2) == -6 and -Fr(3, 2)*(-6) == Fr(3*6, 2) == 9 and Fr(6, 4) == Fr(3, 2) and Fr(-6, 4) == -Fr(3, 2), 'H01 v008 ejemplo 3 y ejercicio B, línea por línea')
ok(1*4 - 2*3 == 4 - 2*3 == 4 - 6 == -2 and 12 - 10 == 2 and 2 - 12 == -10 and 36 - 36 == 0 and (30 + 10, 10 + 40) == (40, 50) and 3*Fr(-7, 10) == Fr(-21, 10) and Fr(-21, 10)*1 == Fr(-21, 10) and Fr(-21, 10) - Fr(-21, 10) == Fr(-21, 10) + Fr(21, 10) == 0 and Fr(21, 10)*1 == Fr(21, 10), 'H01 v008 errores frecuentes, ejemplos 1 a 3, ejercicio C y detenciones')
for _p, _q in itertools.product(range(-3, 4), repeat=2): ok((_p + _q)*(_p + _q) == _p*_p + _p*_q + _q*_p + _q*_q and (_p - _q)*(_p - _q) == _p*_p - _p*_q - _q*_p + _q*_q == _p*_p - 2*_p*_q + _q*_q and (_p*_q)**2 == _p*_q*_p*_q == _p*_p*_q*_q, 'H01 v008 binomios y (pq)², línea por línea')
for a_, b_, c_, d_ in itertools.product(range(-2, 3), repeat=4): ok(2*Fr(a_*c_, 2) == a_*c_ and 2*Fr(b_*d_, 2) == b_*d_ and a_*c_ + a_*d_ + b_*c_ + b_*d_ - 2*b_*c_ - (a_*c_ + b_*d_) == a_*c_ + a_*d_ + b_*c_ + b_*d_ - 2*b_*c_ - a_*c_ - b_*d_ == a_*d_ + b_*c_ - 2*b_*c_ == a_*d_ - b_*c_, 'H01 v008 lectura de det2-idea, línea por línea')
_s01 = open(__file__.replace('qa/rigor/verificar_lote_28.py', 'taller/src/l28/partes/01.scene.js'), encoding='utf-8').read()
ok(_s01.count("OA.scene('det2-") == 8 and "OA.scene('det2-casos'" in _s01 and _s01.count('h1Ritmo(B)') == 4, 'H01 v009 siete escenas; las por pasos con ritmo según la lectura (h1Ritmo en _h01.js)')
# v009 (2-dic): el ritmo de H01 lo da h1Ritmo (4 s por paso más 2,2 s por línea de la lectura); se comprueba en verificar_lote_28_h01.py
# <<< H01 v008
# >>> H02 v008
# Control del prompt maestro (1-dic): H02 «Determinante de tercer orden» v008 (v007 más las correcciones del revisor independiente: área y altura con valor absoluto,
# signo según el orden de las columnas, una operación por línea en los ejemplos 3 y 4, despejes línea por línea). Tres caminos distintos:
#  (1) cada línea numérica o con letras de la hoja se lee del archivo y se evalúa con fracciones exactas (un evaluador de TeX);
#  (2) las mismas cuentas, escritas a mano aquí como números;
#  (3) las escenas se ejecutan con node: lecturas, registro, rótulos que cambian, frases del lienzo y recorrido de la reproducción.
import re as _re2, os as _os2, json as _js2, random as _rd2, subprocess as _sp2
_RZ = _os2.path.dirname(_os2.path.dirname(_os2.path.dirname(_os2.path.abspath(__file__))))
_h02 = open(_RZ + '/taller/src/l28/partes/02.art.html', encoding='utf-8').read()
_s02 = open(_RZ + '/taller/src/l28/partes/02.scene.js', encoding='utf-8').read()
_c02 = [0, 0]  # comprobaciones, igualdades evaluadas desde el texto
def ok2(c, m):
    _c02[0] += 1; ok(c, 'H02 v008 ' + m)
def _d3x(m): return m[0][0]*(m[1][1]*m[2][2] - m[1][2]*m[2][1]) - m[0][1]*(m[1][0]*m[2][2] - m[1][2]*m[2][0]) + m[0][2]*(m[1][0]*m[2][1] - m[1][1]*m[2][0])
class _NoEv(Exception): pass
def _ev(s, env):
    """valor exacto de una expresión TeX sencilla (números, letras sueltas, productos, fracciones, potencias, valor absoluto, determinantes 2×2 y 3×3)"""
    s = _re2.sub(r'(\d)\\,(\d\d\d)', r'\1\2', s)  # 24\,000 es el número 24000
    for q in ('\\left', '\\right', '\\,', '\\;', '\\!', '\\qquad', '\\quad', '✓', '\\small'): s = s.replace(q, ' ')
    s = s.replace('\\ ', ' ').strip()
    if not s: raise _NoEv()
    val = []
    def guarda(x): val.append(x); return ' §%d§ ' % (len(val) - 1)
    def mat(m):
        filas = [[_ev(c, env) for c in f.split('&')] for f in m.group(1).split('\\\\')]
        if len(filas) == 2 and all(len(f) == 2 for f in filas): return guarda(filas[0][0]*filas[1][1] - filas[0][1]*filas[1][0])
        if len(filas) == 3 and all(len(f) == 3 for f in filas): return guarda(_d3x(filas))
        raise _NoEv()
    s = _re2.sub(r'\\begin\{vmatrix\}(.*?)\\end\{vmatrix\}', mat, s)
    s = _re2.sub(r'\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}', lambda m: guarda(_ev(m.group(1), env)/_ev(m.group(2), env)), s)
    s = _re2.sub(r'\\[dt]?frac(\d)(\d)', lambda m: guarda(Fr(int(m.group(1)), int(m.group(2)))), s)
    s = _re2.sub(r'\|([^|]+)\|', lambda m: guarda(abs(_ev(m.group(1), env))), s)
    s = s.replace('{,}', '.').replace('\\cdot', '*').replace(':', '/')
    s = _re2.sub(r'\^\{(\d+)\}', r' ^\1 ', s)
    if '\\' in s or '{' in s or '}' in s or '&' in s: raise _NoEv()
    tok = _re2.findall(r'§\d+§|\^\d+|\d+(?:\.\d+)?|[a-z]|[-+*/()]', s)
    if ''.join(tok) != s.replace(' ', ''): raise _NoEv()
    out = []; prev = None
    for tk in tok:
        if tk[0] == '§': cur = 'V'; py = '_v[%s]' % tk[1:-1]
        elif tk[0] == '^': cur = 'P'; py = '**%s' % tk[1:]
        elif tk[0].isdigit(): cur = 'V'; py = "Fr('%s')" % tk
        elif tk.isalpha():
            if tk not in env: raise _NoEv()
            cur = 'V'; py = "_e['%s']" % tk
        elif tk == '(': cur = '('; py = tk
        elif tk == ')': cur = ')'; py = tk
        else: cur = 'O'; py = tk
        if prev in ('V', ')', 'P') and cur in ('V', '('): out.append('*')
        out.append(py); prev = cur
    try: return eval(''.join(out), {'Fr': Fr, '_v': val, '_e': env, '__builtins__': {}})
    except _NoEv: raise
    except Exception: raise _NoEv()
_rd2.seed(2802)
_ENVS = [dict((ch, Fr(_rd2.choice([-7, -5, -3, -2, 2, 3, 5, 7, 11]), _rd2.choice([1, 2, 3]))) for ch in 'abcdefghipqx') for _ in range(4)]
def _cadena(f, envs, donde, cur=None):
    """comprueba una cadena «A = B = C»; devuelve el último valor en cada entorno (o None si no se pudo evaluar)"""
    partes = f.split('='); res = cur
    for i_, pz in enumerate(partes):
        if i_ == 0 and not pz.strip(): continue
        try: vs = [_ev(pz, e) for e in envs]
        except _NoEv: res = None; continue
        if res is not None:
            _c02[1] += 1; ok2(vs == res, 'cuenta que no calza en «' + donde[:70] + '»: ' + pz.strip()[:50])
        res = vs
    return res
def _trozos(nota, envs, donde):
    for pz in _re2.split(r'\\text\{[^{}]*\}', nota):
        pz = _re2.sub(r'^\^\{\d\}', '', pz.strip())
        if '=' in pz: _cadena(pz, envs, donde)
_PIN = [dict(a=Fr(1), b=Fr(2), c=Fr(3), d=Fr(0), e=Fr(4), f=Fr(5), g=Fr(1), h=Fr(0), i=Fr(6))]
_bloques = _re2.findall(r'\\\[\\begin\{aligned\}(.*?)\\end\{aligned\}\\\]', _h02, _re2.S)
for _b in _bloques:
    envs = _PIN if ('aei&=1\\cdot 4' in _b or 'ceg&=3\\cdot 4' in _b) else _ENVS; cur = None
    if _b.startswith('x-2&=0'): envs = [dict(x=Fr(2))]   # despeje de una ecuación: cada línea tiene que ser cierta en su solución
    if _b.startswith('x+1&=0'): envs = [dict(x=Fr(-1))]
    if _b.startswith('4\\cdot|h|&=4\\cdot h'): envs = [dict(h=Fr(n_, 100)) for n_ in range(1, 251)]       # caso h > 0: cada línea tiene que ser cierta con todo h positivo de la rejilla
    if _b.startswith('4\\cdot|h|&=4\\cdot(-h)'): envs = [dict(h=Fr(-n_, 100)) for n_ in range(1, 201)]   # caso h < 0
    for fila_ in _b.split('\\\\[6pt]'):
        sub = fila_.split('\\\\[-2pt]'); ppal = sub[0].replace('\\\\ &\\quad', ' ').strip()  # una fila larga puede seguir en un segundo renglón
        for nt in sub[1:]:
            nt = nt.strip(); ok2(nt.startswith('&\\ \\ {\\small ') and nt.endswith('}'), 'nota mal formada: ' + nt[:50]); _trozos(nt[len('&\\ \\ {\\small '):-1], envs, nt)
        ok2(ppal.count('&=') == 1 and len(sub) >= 2, 'fila sin su nota o sin «&=»: ' + ppal[:60])
        izq, der = ppal.split('&=', 1)
        if izq.strip():
            cur = None
            if '\\text' not in izq:
                try: cur = [_ev(izq, e) for e in envs]
                except _NoEv: cur = None
        cur = _cadena('=' + der, envs, ppal, cur)
        ok2(cur is not None, 'lado derecho que no se pudo evaluar: ' + ppal[:70])
_sinbloq = _re2.sub(r'\\\[.*?\\\]', ' ', _h02, flags=_re2.S)
for _f in _re2.findall(r'\\\((.*?)\\\)', _sinbloq, _re2.S):
    if '=' not in _f: continue
    lim = _re2.sub(r'\\[a-zA-Z]+', '', _re2.sub(r'\\text\{[^{}]*\}', '', _f))
    if _re2.search(r'[a-zA-Z]', lim): continue  # con letras: son definiciones o ecuaciones; se comprueban a mano más abajo
    _trozos(_f, [{}], _f)
ok2(len(_bloques) >= 83 and _c02[1] >= 600 and sum(1 for _b in _bloques if _b.startswith('x-2&=0') or _b.startswith('x+1&=0')) == 2, 'el evaluador leyó menos bloques o igualdades de lo esperado: %d bloques, %d igualdades' % (len(_bloques), _c02[1]))
# fórmulas bien cerradas (llaves, entornos, \left y \right)
for _m in _re2.finditer(r'\\\[(.*?)\\\]|\\\((.*?)\\\)', _h02, _re2.S):
    _b = _m.group(1) or _m.group(2) or ''; _n = 0; _bad = False
    for _ch in _b:
        _n += (_ch == '{') - (_ch == '}'); _bad = _bad or _n < 0
    ok2(_n == 0 and not _bad and _b.count('\\begin{') == _b.count('\\end{') and _b.count('\\left') == _b.count('\\right'), 'fórmula con llaves o entornos sin cerrar: ' + _b[:60])
ok2(_h02.count('\\(') == _h02.count('\\)') and _h02.count('\\[\\begin{aligned}') == _h02.count('\\end{aligned}\\]'), 'delimitadores de fórmula desparejados')
# pie, animaciones y molde
ok2('AL-L28-H02 · v008 · Pendiente de APR' in _h02 and _h02.count('data-scene=') == 3 and all('data-scene="%s"' % n_ in _h02 for n_ in ('det3-idea', 'det3-num', 'det3-vol')), 'pie v008 y tres animaciones')
ok2(_h02.count('Cómo leer la animación') == 3 and _h02.count('<ul class="keys">') == 3 and 'Se usó sin demostrarlo en esta hoja' in _h02 and 'Símbolos de esta hoja y cómo se leen' in _h02 and 'De la vida cotidiana' in _h02 and _h02.count('<summary>Pista</summary>') == 3 and _h02.count('<summary>Solución paso a paso</summary>') == 3, 'molde: cómo leer, claves, símbolos, usado sin demostrar, ejercicios A, B, C')
ok2(not _re2.search(r'aprobad|\bAPR de', _h02, _re2.I), 'la hoja no declara aprobación')
# v008: las dos imprecisiones del revisor y lo avisado
ok2('el signo dice de qué lado' not in _h02 and 'el signo dice de qué lado' not in _s02 and 'número mide el volumen' not in _h02 and '\\text{área}&=|1200|' in _h02 and '\\text{altura}&=|20|' in _h02 and 'Para tener en cuenta: el signo depende del orden de las columnas' in _h02 and 'Palabras de esta hoja y qué quieren decir' in _h02, 'v008: área y altura con valor absoluto; signo según el orden de las columnas; recuadro de palabras')
ok2(all(t_ in _h02 for t_ in ('sumar un negativo es restar su opuesto', 'Que sumar \\(0\\) o restar \\(0\\) no cambia un número', '\\(x\\cdot 1=x\\)', 'Que una igualdad se mantiene', 'los dos puntos son el signo de dividir', 'los paréntesis grandes con una tabla dentro')), 'v008: lo usado sin demostrar está avisado y los símbolos tienen su lectura')
ok2(all(('<b>%s' % t_) in _h02 or ('<b>%s' % t_.capitalize()) in _h02 for t_ in ('incógnita', 'ecuación', 'factor', 'sumando', 'término', 'opuesto', 'producto', 'plano', 'volumen', 'menor', 'aporte', 'paralelepípedo', 'origen', 'vector', 'coordenadas', 'cota', 'aristas', 'diagonal principal', 'matriz', 'entrada')), 'v008: cada término nuevo está en negrita con su explicación')
# correcciones del revisor independiente (1-dic, sigue v008): puntos 1, 3, 4, 5 y 7
ok2('En los tres casos de arriba se comprobó con números' not in _h02 and 'solo en dos de los tres casos' in _h02 and 'ahí no se comprobó el volumen ni ninguna propiedad' in _h02 and 2*3*4 == 24 == det3([[2, 0, 0], [0, 3, 0], [0, 0, 4]]) and det3([[1, 1, 0], [2, 2, 1], [3, 3, 0]]) == 0 and det3([[1, 2, 3], [0, 4, 5], [1, 0, 6]]) == 22, 'revisor 1: «La fórmula» dice qué se comprobó y en cuáles casos (caja 24 = 24; dos flechas iguales, 0; matriz A, solo la cuenta, 22)')
ok2('distancia de la cara de arriba al plano de la base' not in _h02 and '<b>Altura:</b> distancia entre el plano de la base y el plano de la cara opuesta' in _h02 and 'distancia entre el plano de la base (el suelo) y el plano de la cara opuesta' in _h02, 'revisor 3: altura = distancia entre el plano de la base y el plano de la cara opuesta (vale también con h < 0)')
for _hc in range(-200, 251):  # la cara opuesta es la base trasladada por w: todos sus puntos tienen tercera coordenada h, y la distancia entre los dos planos es |h|
    _hh = Fr(_hc, 100); _W = (Fr(1, 2), Fr(1, 2), _hh); ok2(set(p_[2] + _W[2] for p_ in ((0, 0, 0), (2, 0, 0), (3, 2, 0), (1, 2, 0))) == {_hh} and abs(_hh - 0) == abs(_hh), 'revisor 3: la cara opuesta está en el plano de tercera coordenada h; distancia al suelo |h|')
ok2('una flecha que es suma de múltiplos de otras dos queda en el plano de esas dos' in _h02 and 'Que una flecha que es suma de múltiplos de otras dos queda en el plano de esas dos (ejercicio B)' in _h02 and '<b>Múltiplo de una flecha:</b>' in _h02 and (2*2, 2*5, 2*8) == (4, 10, 16) and tuple(2*y_ + (-1)*x_ for x_, y_ in zip((1, 4, 7), (2, 5, 8))) == (3, 6, 9), 'revisor 4: ejercicio B explica por qué la tercera columna queda en el plano de las otras dos, y la regla está en «Se usó sin demostrarlo»')
ok2(all(t_ in _h02 for t_ in ('<b>Números enteros:</b>', 'Los <b>números enteros</b> son los que no llevan parte decimal', '<b>Paralelos:</b>', 'dos lados son <b>paralelos</b> cuando', '<b>Área:</b> cuánta superficie cubre una figura plana', 'El <b>área</b> de una figura plana es cuánta superficie cubre', '<b>Cuerpo:</b>', '<b>Cara:</b>', '<b>Base:</b>', '<b>Cara opuesta:</b>', '<b>Capacidad:</b>', '<b>Expresión:</b>', '<b>Igualdad:</b>', '<b>Comprobar:</b>', '<b>Demostrar:</b>')), 'revisor 5: área, paralelos, números enteros y los demás términos, en «Palabras de esta hoja» y en su primer uso')
ok2(_h02.index('Los <b>números enteros</b>') < _h02.index('números enteros cuyo producto') and _h02.index('<b>Paralelos:</b>') < _h02.index('<b>Paralelogramo:</b>') and _h02.index('<b>Cara:</b>') < _h02.index('cuerpo de seis caras') and _h02.index('<b>Cuerpo:</b>') > _h02.index('un cuerpo (una figura del espacio'), 'revisor 5: cada término se explica antes de usarse, o en el mismo lugar')
ok2('sin descontar el espesor de las paredes ni del fondo' in _h02 and 'se contó el volumen del cuerpo completo como capacidad' in _h02, 'revisor 7: el ejercicio C avisa que se toma el volumen del cuerpo como capacidad, sin el espesor de las paredes')
ok2('primero \\(24+10+(-12)=34+(-12)\\) y debajo \\(34+(-12)=22\\)' in _h02 and 'Lee la franja «Qué muestra», arriba de la figura' in _h02, 'revisor 2 y 6: «Cómo leer» nombra la franja de la escena de volumen y las dos filas del paso 5')
# correcciones del segundo revisor independiente (1-dic, sigue v008): E1, I1, I2, I3, I4, P6 y P10
# E1: de los seis órdenes de las columnas, tres dan 4h y tres dan −4h; cambia el signo con un intercambio de dos columnas, no con cualquier reordenamiento
_UVW = {'u': (Fr(2), Fr(0), Fr(0)), 'v': (Fr(1), Fr(2), Fr(0))}
def _d6(o_, hh_):
    c_ = [dict(_UVW, w=(Fr(1, 2), Fr(1, 2), hh_))[k_] for k_ in o_]; return det3([[c_[j_][i_] for j_ in range(3)] for i_ in range(3)])
ok2([''.join(o_) for o_ in itertools.permutations('uvw')] == ['uvw', 'uwv', 'vuw', 'vwu', 'wuv', 'wvu'] and 3*2 == 6 and 6*1 == 6, 'E1: son seis órdenes')
ok2([_d6(o_, Fr(2)) for o_ in ('uvw', 'vwu', 'wuv', 'vuw', 'uwv', 'wvu')] == [8, 8, 8, -8, -8, -8], 'E1: los seis órdenes con h = 2 dan 8, 8, 8, −8, −8, −8')
for _hc in range(-200, 251):
    _hh = Fr(_hc, 100)
    ok2(all(_d6(o_, _hh) == 4*_hh for o_ in ('uvw', 'vwu', 'wuv')) and all(_d6(o_, _hh) == -4*_hh for o_ in ('vuw', 'uwv', 'wvu')) and all(abs(_d6(''.join(o_), _hh)) == 4*abs(_hh) for o_ in itertools.permutations('uvw')), 'E1: seis órdenes en la rejilla de h (de −2 a 2,5): tres dan 4h, tres dan −4h, y el volumen es el mismo')
    # I1: 4·|h| = |4h|, caso por caso
    ok2((abs(_hh) == _hh and 4*abs(_hh) == 4*_hh == abs(4*_hh) and 4*_hh > 0) if _hh > 0 else ((abs(_hh) == 0 and 4*abs(_hh) == 0 == abs(4*_hh)) if _hh == 0 else (abs(_hh) == -_hh and 4*abs(_hh) == 4*(-_hh) == -(4*_hh) == -4*_hh == abs(4*_hh) and 4*_hh < 0 and -4*_hh > 0)), 'I1: 4·|h| = |4h| en el caso de h = %s' % _hh)
# los cuatro órdenes que faltaban, con h = 2, a mano: menores, aportes y sumas
_m = Fr(1, 2)
ok2(_m*0 == 0 and 2*2 == 4 and 0 - 4 == -4 and 2*(-4) == -8 and 0*0 == 0 and 2*0 == 0 and 0 - 0 == 0 and -_m*0 == 0 and 0*2 == 0 and _m*0 == 0 and 1*0 == 0 and -8 + 0 == -8 and -8 + 0 + 0 == -8 == _d6('uwv', Fr(2)), 'E1: orden u, w, v con h = 2: −8')
ok2(2*0 == 0 and 0*0 == 0 and _m*0 == 0 and 0 - 0 == 0 and -1*0 == 0 and 0*2 == 0 and 2*2 == 4 and 0 - 4 == -4 and 2*(-4) == -8 and 0 + 0 == 0 and 0 + (-8) == -8 == _d6('wvu', Fr(2)), 'E1: orden w, v, u con h = 2: −8')
ok2(_m*0 == 0 and 0*2 == 0 and 0 - 0 == 0 and 1*0 == 0 and 2*0 == 0 and 0*0 == 0 and -_m*0 == 0 and 2*2 == 4 and 4 - 0 == 4 and 2*4 == 8 and 0 + 0 == 0 and 0 + 8 == 8 == _d6('vwu', Fr(2)), 'E1: orden v, w, u con h = 2: 8')
ok2(0*0 == 0 and 2*0 == 0 and 0 - 0 == 0 and _m*0 == 0 and 2*2 == 4 and 0 - 4 == -4 and -2*(-4) == 8 and 0*2 == 0 and 1*0 == 0 and 0 + 8 == 8 and 8 + 0 == 8 == _d6('wuv', Fr(2)), 'E1: orden w, u, v con h = 2: 8')
ok2(all(_h02.count(t_) == 1 for t_ in ('\\begin{vmatrix}2&\\frac12&1\\\\0&\\frac12&2\\\\0&2&0\\end{vmatrix}', '\\begin{vmatrix}\\frac12&1&2\\\\\\frac12&2&0\\\\2&0&0\\end{vmatrix}', '\\begin{vmatrix}1&\\frac12&2\\\\2&\\frac12&0\\\\0&2&0\\end{vmatrix}', '\\begin{vmatrix}\\frac12&2&1\\\\\\frac12&0&2\\\\2&0&0\\end{vmatrix}')), 'E1: los cuatro determinantes que faltaban están escritos en la hoja')
ok2(all(t_ in _h02 for t_ in ('\\(\\vec u\\), \\(\\vec v\\), \\(\\vec w\\): \\(8\\). Es el orden de partida.', '\\(\\vec v\\), \\(\\vec u\\), \\(\\vec w\\): \\(-8\\). Un intercambio (primera y segunda columnas).', '\\(\\vec u\\), \\(\\vec w\\), \\(\\vec v\\): \\(-8\\). Un intercambio (segunda y tercera).', '\\(\\vec w\\), \\(\\vec v\\), \\(\\vec u\\): \\(-8\\). Un intercambio (primera y tercera).', '\\(\\vec v\\), \\(\\vec w\\), \\(\\vec u\\): \\(8\\). Dos intercambios seguidos', '\\(\\vec w\\), \\(\\vec u\\), \\(\\vec v\\): \\(8\\). Dos intercambios seguidos')), 'E1: la lista de los seis órdenes con su valor')
# cada orden sale del de partida con los intercambios que dice la hoja
def _sw(o_, a_, b_): l_ = list(o_); l_[a_], l_[b_] = l_[b_], l_[a_]; return ''.join(l_)
ok2(_sw('uvw', 0, 1) == 'vuw' and _sw('uvw', 1, 2) == 'uwv' and _sw('uvw', 0, 2) == 'wvu' and _sw(_sw('uvw', 0, 1), 1, 2) == 'vwu' and _sw(_sw('uvw', 0, 2), 1, 2) == 'wuv', 'E1: un intercambio lleva a v,u,w; u,w,v; w,v,u; dos intercambios, a v,w,u y a w,u,v')
ok2('en otro orden. <b>Cómo:</b>' not in _h02 and 'es al revés' not in _h02 and 'al revés, cambia' not in _s02 and 'Cuando dos de las tres columnas se cambian de lugar entre sí (un <b>intercambio</b> de columnas), el determinante pasa a su opuesto: si no vale \\(0\\), eso le cambia el signo; si vale \\(0\\), sigue en \\(0\\), porque el opuesto de \\(0\\) es \\(0\\) (un número más su opuesto da \\(0\\), y \\(0+0=0\\))' in _h02 and 'El signo no cambia con cualquier otro reordenamiento' in _h02 and 'pero no cambia con cualquier cambio de orden' in _h02 and 'si dos de las tres flechas se cambian de lugar como columnas, el determinante pasa a su opuesto; cuando no vale \\(0\\), eso le cambia el signo, y cuando vale \\(0\\), sigue en \\(0\\)' in _h02 and "L('con las columnas en el orden }\\\\vec u,\\\\ \\\\vec v,\\\\ \\\\vec w\\\\text{'" in _s02, 'E1: la hoja y la lectura dicen que el signo cambia con un intercambio de dos columnas, no con cualquier otro orden')
# cuarto revisor (imprecisión): un intercambio de dos columnas lleva el determinante a su OPUESTO; cambia de signo solo si no vale 0 (con h = 0, los órdenes u, v, w y v, u, w dan 0 y 0)
ok2(all(x_ not in _h02 for x_ in ('cambia siempre de signo', 'cambia siempre el signo', 'Cambia cuando dos', 'el signo cambia si dos de las tres flechas')) and all(x_ in _h02 for x_ in ('Cuando dos columnas se cambian de lugar entre sí, el determinante pasa a su opuesto. Si no vale \\(0\\), eso le cambia el signo', 'Si vale \\(0\\), sigue en \\(0\\) y no hay signo que cambie: con \\(h=0\\), los órdenes \\(\\vec u\\), \\(\\vec v\\), \\(\\vec w\\) y \\(\\vec v\\), \\(\\vec u\\), \\(\\vec w\\) dan \\(4\\cdot 0=0\\) y \\(-4\\cdot 0=0\\).', 'Que al cambiar de lugar dos columnas el determinante pasa siempre a su opuesto (cambia de signo si no vale \\(0\\) y sigue en \\(0\\) si vale \\(0\\)) es una propiedad general', 'y que al cambiar de lugar dos columnas el determinante pasa siempre a su opuesto: cambia de signo si no vale \\(0\\) y sigue en \\(0\\) si vale \\(0\\) (hoja «Propiedades de los determinantes»')) and _h02.index('El <b>opuesto</b> de un número es') < _h02.index('el determinante pasa a su opuesto') and "hc === 0 ? L('el opuesto de cero es cero', '\\\\text{con dos columnas cambiadas de lugar: }0') : L('el signo cambia al cambiar de lugar dos columnas'" in _s02 and 4*0 == 0 == -4*0 and -0 == 0, 'revisor 4 (imprecisión): un intercambio lleva el determinante a su opuesto; con determinante 0 no hay signo que cambie (hoja y lectura de det3-vol)')
for _hc in range(-200, 251):
    _hh = Fr(_hc, 100); _du = det3([[2, 1, Fr(1, 2)], [0, 2, Fr(1, 2)], [0, 0, _hh]]); _dv = det3([[1, 2, Fr(1, 2)], [2, 0, Fr(1, 2)], [0, 0, _hh]])
    ok2(_dv == -_du == -4*_hh and ((_du > 0) != (_dv > 0) if _hh != 0 else _du == _dv == 0), 'revisor 4 (imprecisión): órdenes u, v, w y v, u, w: opuestos; signos distintos si h no es 0, y 0 y 0 si h = 0')
ok2('que al sumar varios números se pueden agrupar y cambiar de orden (así se juntan \\(-2+2\\) en \\(x-2+2\\) y los términos con \\(x\\) del ejemplo 4)' in _h02 and 'Queda plano porque solo quedan, a lo más, dos flechas distintas, y dos flechas que salen de un mismo punto están siempre en un mismo plano' in _h02 and 'esto se usa sin demostrarlo. Entonces la receta tiene que dar \\(0\\)' in _h02 and 'Que dos flechas que salen de un mismo punto están siempre en un mismo plano (caso del signo' in _h02, 'revisor 4 (observaciones): agrupar y cambiar de orden al sumar, avisado; por qué dos flechas iguales dan un cuerpo plano, avisado')
ok2('Los ejemplos con números no bastan' in _h02 and 'para cualquier \\(h\\), \\(4\\cdot|h|=|4h|\\)' in _h02 and sum(1 for _b in _bloques if _b.startswith('4\\cdot|h|&=4\\cdot h') or _b.startswith('4\\cdot|h|&=4\\cdot(-h)') or _b.startswith('4\\cdot|0|&=4\\cdot 0')) == 3 and 4*abs(0) == 4*0 == 0 == abs(4*0), 'I1: la igualdad 4·|h| = |4h| está hecha en general, en los tres casos')
ok2('restar un negativo es sumar}' not in _h02 and '\\text{restar el opuesto de un número}' in _h02 and '-(-bfg)=+bfg' in _h02 and '(-b)\\cdot fg=-(bfg)' in _h02 and 'restar el opuesto de un número es sumar ese número' in _h02 and '\\((-b)\\cdot x=-(b\\cdot x)\\) y \\(a\\cdot(-x)=-(a\\cdot x)\\)' in _h02, 'I2: con letras se dice «restar el opuesto de un número es sumar ese número», y está avisado')
for a_, b_, x_ in itertools.product([Fr(n_, 2) for n_ in range(-6, 7)], repeat=3): ok2((-b_)*x_ == -(b_*x_) and a_*(-x_) == -(a_*x_) and a_ - (-b_) == a_ + b_ and a_ + (-b_) == a_ - b_, 'I2: reglas del opuesto (rejilla)')
ok2('las aristas de un cuerpo de seis caras' not in _h02 and 'Las tres <b>aristas</b> de la caja' not in _h02 and 'La caja tiene doce <b>aristas</b>' in _h02 and 'tres de las doce aristas de un cuerpo: las que salen de un mismo vértice (esquina)' in _h02 and '<b>Vértice:</b>' in _h02 and 8*3 == 24 and Fr(24, 2) == 12, 'I3: tres de las doce aristas, las que salen de un mismo vértice; 8 · 3 : 2 = 12')
# un paralelepípedo: 8 vértices (los 2·2·2 modos de sumar o no cada flecha) y 12 aristas (pares de vértices que difieren en una sola flecha)
_vs = list(itertools.product((0, 1), repeat=3)); ok2(len(_vs) == 8 and sum(1 for p_, q_ in itertools.combinations(_vs, 2) if sum(abs(x_ - y_) for x_, y_ in zip(p_, q_)) == 1) == 12 and all(sum(1 for q_ in _vs if sum(abs(x_ - y_) for x_, y_ in zip(p_, q_)) == 1) == 3 for p_ in _vs), 'I3: 8 vértices, 12 aristas, 3 aristas por vértice')
ok2('superficie lisa' not in _h02 and _h02.count('superficie sin fin que no se curva en ninguna dirección: si dos puntos están en ella, toda la recta que pasa por los dos también está en ella') == 2, 'I4: plano, descrito sin «lisa», en el recuadro de palabras y en el ejercicio B')
ok2('sumarlo es restar' not in _h02 and '&=x^{2}+(-x)-2\\\\[-2pt]' in _h02 and '\\text{es restar ese número: }+(-x)=-x' in _h02, 'P6: ejemplo 4, paso 5: línea intermedia x² + (−x) − 2')
ok2(_h02.count('roducto cruz') == 3 and _h02.count('una operación entre dos flechas del espacio que da otra flecha') == 3 and '<b>Producto cruz:</b>' in _h02, 'P10: cada vez que se nombra el producto cruz se dice qué es')
# (2) las cuentas, escritas a mano
for _hc in range(-200, 251):
    _hh = Fr(_hc, 100); _D = det3([[1, 2, Fr(1, 2)], [2, 0, Fr(1, 2)], [0, 0, _hh]])
    ok2(0*_hh - Fr(1, 2)*0 == 0 and 1*0 == 0 and 2*_hh - Fr(1, 2)*0 == 2*_hh - 0 == 2*_hh and -2*(2*_hh) == -4*_hh and 2*0 - 0*0 == 0 and Fr(1, 2)*0 == 0 and 0 + (-4*_hh) + 0 == -4*_hh + 0 == -4*_hh == _D == -det3([[2, 1, Fr(1, 2)], [0, 2, Fr(1, 2)], [0, 0, _hh]]) and abs(_D) == 4*abs(_hh), 'v008 para tener en cuenta: con las columnas v, u, w el determinante es −4h y el volumen no cambia (h de −2 a 2,5)')
ok2(4*2 == 8 and -4*2 == -8 and abs(8) == 8 == abs(-8), 'v008 para tener en cuenta: h = 2 da 8 y −8')
for a_, b_, c_, d_, e_, f_, g_, h_, i_ in itertools.product((-2, 0, 3), (-1, 2), (0, 5), (-3, 1), (2, -2), (0, 4), (1, -1), (3, 0), (-2, 2)):
    ok2(det3([[b_, a_, c_], [e_, d_, f_], [h_, g_, i_]]) == -det3([[a_, b_, c_], [d_, e_, f_], [g_, h_, i_]]) and -b_*(d_*i_ - f_*g_) == -b_*d_*i_ - (-b_)*f_*g_ == -b_*d_*i_ - (-(b_*f_*g_)) == -b_*d_*i_ + b_*f_*g_ and (-b_)*(f_*g_) == -(b_*f_*g_), 'v008: cambiar de lugar las dos primeras columnas cambia el signo (rejilla); distribución de −b en dos líneas')
    ok2(e_*i_ - f_*0 == e_*i_ - 0 == e_*i_ and 0*i_ - f_*0 == 0 - f_*0 == 0 - 0 == 0 and 0*0 - e_*0 == 0 - e_*0 == 0 and a_*(e_*i_) - b_*0 + c_*0 == a_*e_*i_ - b_*0 + c_*0 == a_*e_*i_ - 0 + c_*0 == a_*e_*i_ - 0 + 0 == a_*e_*i_ + 0 == a_*e_*i_, 'v008 ejemplo 3: demostración triangular, una operación por línea')
for x_ in _G + [Fr(7), Fr(-9, 4)]:
    ok2(x_*(x_ - 1) + (-2) + 0 == x_*(x_ - 1) - 2 + 0 == x_*(x_ - 1) - 2 == x_*x_ - x_*1 - 2 == x_**2 - x_*1 - 2 == x_**2 - x_ - 2, 'v008 ejemplo 4 paso 4, línea por línea')
    ok2((x_ - 2)*(x_ + 1) == x_*(x_ + 1) - 2*(x_ + 1) == x_*x_ + x_*1 - 2*(x_ + 1) == x_*x_ + x_*1 - 2*x_ - 2*1 == x_**2 + x_ - 2*x_ - 2 == x_**2 + (1 - 2)*x_ - 2 == x_**2 + (-1)*x_ - 2 == x_**2 + (-x_) - 2 == x_**2 - x_ - 2 and (-1)*x_ == -x_, 'v008 ejemplo 4 paso 5: (x − 2)(x + 1), línea por línea')
    for p_, q_ in itertools.product((-2, 1, 3), repeat=2): ok2((x_ + p_)*(x_ + q_) == x_*(x_ + q_) + p_*(x_ + q_) == x_*x_ + x_*q_ + p_*(x_ + q_) == x_**2 + q_*x_ + p_*x_ + p_*q_ == x_**2 + (q_ + p_)*x_ + p_*q_ == x_**2 + (p_ + q_)*x_ + p_*q_, 'v008 ejemplo 4 paso 5: (x + p)(x + q), línea por línea')
ok2(sorted((p_, q_) for p_ in range(-50, 51) for q_ in range(p_, 51) if p_*q_ == -2) == [(-2, 1), (-1, 2)] and 1 + (-2) == -1 and -1 + 2 == 1 and -2*1 == -2 and -2 + 1 == -1, 'v008 ejemplo 4: las dos parejas de enteros de producto −2 y sus sumas')
ok2(2 - 2 == 0 and 2 - 2 + 2 == 0 + 2 == 2 and -2 + 2 == 0 and -1 + 1 == 0 and -1 + 1 - 1 == 0 - 1 == -1 and 1 - 1 == 0, 'v008 ejemplo 4: los dos despejes, línea por línea')
ok2(40*30 - 10*0 == 1200 - 10*0 == 1200 - 0 == 1200 and abs(1200) == 1200 and abs(20) == 20 and 1200*20 == 24000 == abs(det3([[40, 10, 5], [0, 30, 5], [0, 0, 20]])), 'v008 ejercicio C: comprobación con |determinante de la base| por |tercera coordenada|')
ok2(4*6 == 24 and 5*0 == 0 and 24 - 0 == 24 and 1*24 == 24 and 0*6 == 0 and 5*1 == 5 and 0 - 5 == -5 and -2*(-5) == 10 and 0*0 == 0 and 4*1 == 4 and 0 - 4 == -4 and 3*(-4) == -12 and 24 + 10 == 34 and 34 + (-12) == 34 - 12 == 22 == det3([[1, 2, 3], [0, 4, 5], [1, 0, 6]]), 'encabezado y ejemplo 1: menores 24, −5, −4; aportes 24, 10, −12; suma 22')
ok2(2*3 == 6 and 6*4 == 24 and 3*4 == 12 and 0*0 == 0 and 12 - 0 == 12 and 2*12 == 24 and 0*4 == 0 and -0*0 == 0 and 3*0 == 0 and 24 + 0 == 24 and det3([[2, 0, 0], [0, 3, 0], [0, 0, 4]]) == 24, 'caja 2 × 3 × 4: volumen 24 y determinante 24')
ok2(2*0 == 0 and 1*3 == 3 and 0 - 3 == -3 and 1*(-3) == -3 and -1*(-3) == 3 and 2*3 == 6 and 6 - 6 == 0 and 0*0 == 0 and -3 + 3 == 0 and 0 + 0 == 0 and det3([[1, 1, 0], [2, 2, 1], [3, 3, 0]]) == 0 and -3 + (-3) == -6 and -6 + 0 == -6, 'caso del signo: dos columnas iguales dan 0; con signo + daría −6')
ok2(all(det3([[p_, p_, r_], [q_, q_, s_], [t_, t_, u_]]) == 0 for p_, q_, t_, r_, s_, u_ in itertools.product(range(-2, 3), repeat=6)), 'dos columnas iguales: determinante 0 (rejilla de enteros)')
ok2(1*4 == 4 and 4*6 == 24 and 2*5 == 10 and 10*1 == 10 and 3*0 == 0 and 0*0 == 0 and 24 + 10 == 34 and 34 + 0 == 34 and 3*4 == 12 and 12*1 == 12 and 1*5 == 5 and 5*0 == 0 and 2*0 == 0 and 0*6 == 0 and 12 + 0 == 12 and 34 - 12 == 22, 'seis productos con la matriz del encabezado: 34 − 12 = 22')
for a_, b_, c_, d_, e_, f_, g_, h_, i_ in itertools.product((-2, 0, 3), (-1, 2), (0, 5), (-3, 1), (2, -2), (0, 4), (1, -1), (3, 0), (-2, 2)):
    ok2(a_*(e_*i_ - f_*h_) - b_*(d_*i_ - f_*g_) + c_*(d_*h_ - e_*g_) == a_*e_*i_ - a_*f_*h_ - b_*(d_*i_ - f_*g_) + c_*(d_*h_ - e_*g_) == a_*e_*i_ - a_*f_*h_ - b_*d_*i_ + b_*f_*g_ + c_*(d_*h_ - e_*g_) == a_*e_*i_ - a_*f_*h_ - b_*d_*i_ + b_*f_*g_ + c_*d_*h_ - c_*e_*g_ == a_*e_*i_ + b_*f_*g_ + c_*d_*h_ - c_*e_*g_ - a_*f_*h_ - b_*d_*i_ == det3([[a_, b_, c_], [d_, e_, f_], [g_, h_, i_]]), 'la misma fórmula, desarrollada: cada línea (rejilla de enteros)')
    ok2(det3([[a_, b_, c_], [0, e_, f_], [0, 0, i_]]) == a_*(e_*i_ - f_*0) - b_*(0*i_ - f_*0) + c_*(0*0 - e_*0) == a_*e_*i_, 'ejemplo 3: triangular superior, determinante = producto de la diagonal')
ok2(2*2 == 4 and 1*0 == 0 and 4 - 0 == 4 and abs(4) == 4 and det2(2, 1, 0, 2) == 4, 'área de la base: 4')
for _hc in range(-200, 251):
    _hh = Fr(_hc, 100); _D = det3([[2, 1, Fr(1, 2)], [0, 2, Fr(1, 2)], [0, 0, _hh]])
    ok2(2*_hh - Fr(1, 2)*0 == 2*_hh and 0*_hh - Fr(1, 2)*0 == 0 and 0*0 - 2*0 == 0 and 2*(2*_hh) - 1*0 + Fr(1, 2)*0 == 4*_hh == _D and abs(_D) == 4*abs(_hh) and (_D > 0) == (_hh > 0) and (_D == 0) == (_hh == 0), 'volumen: determinante 4h, volumen |4h| = 4|h|, signo según h (h de −2 a 2,5, de centésima en centésima)')
ok2(4*2 == 8 and abs(2) == 2 and 4*0 == 0 and 4*Fr(-3, 2) == -6 and abs(Fr(-3, 2)) == Fr(3, 2) and 4*Fr(3, 2) == 6 and abs(-6) == 6, 'volumen: los tres casos con números (h = 2, 0, −1,5)')
ok2(1*5 == 5 and (-2)*4 == -8 and 5 - (-8) == 5 + 8 == 13 and 2*13 == 26 and 3*5 == 15 and (-2)*(-1) == 2 and 15 - 2 == 13 and -(-1) == 1 and 1*13 == 13 and 3*4 == 12 and 1*(-1) == -1 and 12 - (-1) == 12 + 1 == 13 and 0*13 == 0 and 26 + 13 == 39 and 39 + 0 == 39 == det3([[2, -1, 0], [3, 1, -2], [-1, 4, 5]]), 'ejemplo 2: 39')
ok2(3*(-2) == -6 and 4*0 == 0 and -6 - 0 == -6 and 2*(-6) == -12 and 0*(-2) == 0 and 0 - 0 == 0 and -5*0 == 0 and 3*0 == 0 and (-1)*0 == 0 and -12 + 0 == -12 and 2*3 == 6 and 6*(-2) == -12 == det3([[2, 5, -1], [0, 3, 4], [0, 0, -2]]), 'ejemplo 3: −12')
for x_ in _G + [Fr(7), Fr(-9, 4)]:
    ok2(x_*1 - 1*1 == x_ - 1 and 2*1 - 1*0 == 2 and -1*2 == -2 and 2*1 - x_*0 == 2 and 0*2 == 0 and x_*(x_ - 1) + (-2) + 0 == x_*(x_ - 1) - 2 == x_*x_ - x_*1 - 2 == x_*x_ - x_ - 2 == det3([[x_, 1, 0], [2, x_, 1], [0, 1, 1]]) == (x_ - 2)*(x_ + 1) == x_*x_ + x_*1 - 2*x_ - 2*1 == x_*x_ + x_ - 2*x_ - 2, 'ejemplo 4: determinante x² − x − 2 = (x − 2)(x + 1)')
    for p_, q_ in itertools.product((-2, 1, 3), repeat=2): ok2((x_ + p_)*(x_ + q_) == x_*x_ + x_*q_ + p_*x_ + p_*q_ == x_*x_ + (p_ + q_)*x_ + p_*q_, 'ejemplo 4: (x + p)(x + q)')
ok2(-2 + 1 == -1 and -2*1 == -2 and 2 - 2 + 2 == 0 + 2 == 2 and -1 + 1 - 1 == 0 - 1 == -1 and [x_ for x_ in range(-60, 61) if det3([[x_, 1, 0], [2, x_, 1], [0, 1, 1]]) == 0] == [-1, 2], 'ejemplo 4: raíces 2 y −1, y ninguna otra entera (un polinomio de grado 2 tiene a lo más 2)')
ok2(2*1 == 2 and 1*1 == 1 and 2 - 1 == 1 and 2*1 == 2 and 1*0 == 0 and 2 - 0 == 2 and -1*2 == -2 and 2*1 - 2*0 == 2 and 0*2 == 0 and 2 + (-2) == 0 and 0 + 0 == 0 and det3([[2, 1, 0], [2, 2, 1], [0, 1, 1]]) == 0, 'ejemplo 4: comprobación con x = 2')
ok2((-1)*1 == -1 and -1 - 1 == -2 and (-1)*(-2) == 2 and 2*1 - (-1)*0 == 2 and 2 + (-2) == 0 and det3([[-1, 1, 0], [2, -1, 1], [0, 1, 1]]) == 0, 'ejemplo 4: comprobación con x = −1')
ok2((-1)*0 == 0 and 4*1 == 4 and 0 - 4 == -4 and 3*(-4) == -12 and 1*0 == 0 and 4*2 == 8 and 0 - 8 == -8 and -0*(-8) == 0 and 1*1 == 1 and (-1)*2 == -2 and 1 - (-2) == 1 + 2 == 3 and 2*3 == 6 and -12 + 0 == -12 and -12 + 6 == -6 == det3([[3, 0, 2], [1, -1, 4], [2, 1, 0]]), 'ejercicio A: −6')
ok2(5*9 == 45 and 6*8 == 48 and 45 - 48 == -3 and 1*(-3) == -3 and 4*9 == 36 and 6*7 == 42 and 36 - 42 == -6 and -2*(-6) == 12 and 4*8 == 32 and 5*7 == 35 and 32 - 35 == -3 and 3*(-3) == -9 and -3 + 12 == 9 and 9 + (-9) == 9 - 9 == 0 == det3([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) and abs(0) == 0, 'ejercicio B: 0')
ok2((2*2, 2*5, 2*8) == (4, 10, 16) and (1 - 4, 4 - 10, 7 - 16) == (-3, -6, -9) and (-3 + 3, -6 + 6, -9 + 9) == (0, 0, 0) and (4 - 1, 10 - 4, 16 - 7) == (3, 6, 9), 'ejercicio B: la tercera columna es dos veces la segunda menos la primera')
ok2(30*20 == 600 and 5*0 == 0 and 600 - 0 == 600 and 40*600 == 24000 and 0*20 == 0 and 0 - 0 == 0 and -10*0 == 0 and 0*0 == 0 and 30*0 == 0 and 5*0 == 0 and 24000 + 0 == 24000 == det3([[40, 10, 5], [0, 30, 5], [0, 0, 20]]) and abs(24000) == 24000 and Fr(24000, 1000) == 24 and 40*30 == 1200 and 10*0 == 0 and 1200 - 0 == 1200 == det2(40, 10, 0, 30) and 1200*20 == 24000, 'ejercicio C: 24 000 cm³, 24 litros; por base por altura, 1200 · 20 = 24 000')
# (3) las escenas, ejecutadas con node
_JS = r"""
const fs = require('fs'), R = process.argv[1];
const OA = {scenes:{}, mj:false, scene(n, d){ this.scenes[n] = d; }, num(v, d){ let s = v.toFixed(d); if (Number(s) === 0) s = (0).toFixed(d); return s.replace('.', '{,}'); }};
globalThis.OA = OA; globalThis.window = {};
(0, eval)(['_txt.js', '_det.js', '02.scene.js'].map(f => fs.readFileSync(R + '/taller/src/l28/partes/' + f, 'utf8')).join('\n'));
function corre(def, v){ const txt = [], labs = {}, kids = [{}].concat(def.labels.map(l => ({dataset:{tex:l[1]}, replaceChildren(){}, id:l[0]})));
  const canvas = {clientWidth:340, parentNode:{children:kids}};
  const ctx = new Proxy({canvas}, {get(t, k){ if (k in t) return t[k]; if (k === 'fillText') return (s) => { txt.push(String(s)); }; if (k === 'measureText') return () => ({width:60}); if (k === 'createLinearGradient') return () => ({addColorStop(){}}); return () => {}; }, set(t, k, x){ t[k] = x; return true; }});
  const W = def.world, w = 340, h = 340*def.aspect;
  const S = {W, world:W, ctx, w, h, C:{ink:'#000', muted:'#666', sec:'#00f', rise:'#f80', tan:'#800', alt:'#080', bg:'#fff', grid:'#ccc'}, X:x => (x - W.x0)/(W.x1 - W.x0)*w, Y:y => h - (y - W.y0)/(W.y1 - W.y0)*h,
    line(){}, poly(){}, arc(){}, lab(id, px, py, ax, ay, show){ labs[id] = show ? [Math.round(px), Math.round(py)] : null; }, labW(){ return 60; }};
  def.draw(S, v); const din = {}; kids.slice(1).forEach(k => { din[k.id] = k.dataset.tex; });
  return {txt, labs, din, lectura:def.readout(v)[0][1], pie:def.caption(v)}; }
const out = {};
for (const n of Object.keys(OA.scenes)){ const def = OA.scenes[n], o = out[n] = {run:def.anim.run, world:def.world, aspect:def.aspect, labels:def.labels, est:[], rec:[]};
  if (n === 'det3-vol'){ for (let c = -20; c <= 25; c++){ const v = {h:c/10}; def.onInput(v); o.est.push(Object.assign({h:c/10}, corre(def, v))); }
    for (let i = 0; i <= 1000; i++){ const v = {}; def.anim.apply(i/1000, v); const r = corre(def, v); o.rec.push({p:i/1000, h:v.h, txt:r.txt, din:r.din, lectura:r.lectura, pie:r.pie}); } }
  else { for (let k = 1; k <= 5; k++){ const v = {paso:k}; def.onInput(v); o.est.push(Object.assign({k}, corre(def, v))); }
    for (let i = 0; i <= 1000; i++){ const v = {}; def.anim.apply(i/1000, v); o.rec.push({p:i/1000, k:v.paso, u:v.u}); } } }
process.stdout.write(JSON.stringify(out));
"""
try: _esc = _js2.loads(_sp2.run(['node', '-e', _JS, _RZ], capture_output=True, text=True, timeout=120, check=True).stdout)
except Exception as _x: _esc = None; ok2(False, 'no se pudieron ejecutar las escenas con node: ' + str(_x)[:300])
def _lineas(lec):
    ok2(lec.startswith('\\begin{aligned}') and lec.endswith('\\end{aligned}'), 'lectura que no viene de dtPasos')
    ls = lec[len('\\begin{aligned}'):-len('\\end{aligned}')].split('\\\\[5pt]'); out_ = []
    for n_, l_ in enumerate(ls):
        pre = '&\\textbf{%d.}\\ \\ ' % (n_ + 1); ok2(l_.startswith(pre), 'línea de lectura sin su número'); out_.append(l_[len(pre):].split('\\\\[-3pt]&\\qquad{\\small')[0].replace('\\\\[2pt]&\\qquad\\quad', ' '))  # una línea larga puede seguir en un segundo renglón
    return out_
def _lee(ls, envs, donde):
    cur = None; n0 = _c02[1]
    for l_ in ls:
        if l_.startswith('='): cur = _cadena(l_, envs, donde + ' · ' + l_, cur); ok2(cur is not None, 'línea de lectura que no se pudo evaluar: ' + l_[:60])
        elif '\\text' in l_: _trozos(l_, envs, donde + ' · ' + l_); cur = None
        else: cur = _cadena(l_, envs, donde + ' · ' + l_)
    return _c02[1] - n0
def _frases(txts, donde):
    for t_ in txts:
        if _re2.fullmatch(r'\d', t_): continue  # número de orden de cada fila del registro
        ok2(len(t_) <= 50 and not _re2.search(r'\d|[=+<>|·−]', t_), 'frase del lienzo de más de 50 caracteres o con números o signos como texto plano (%s): %s' % (donde, t_))
if _esc:
    ok2(sorted(_esc) == ['det3-idea', 'det3-num', 'det3-vol'], 'tres escenas definidas')
    for _n in ('det3-idea', 'det3-num'):
        _e = _esc[_n]; _ct = [len(_lineas(s_['lectura'])) for s_ in _e['est']]
        ok2(_ct == ([2, 5, 8, 11, 13] if _n == 'det3-idea' else [2, 8, 14, 20, 25]), _n + ': la lectura crece paso a paso y no pierde líneas')
        ok2(all(_lineas(_e['est'][j_]['lectura']) == _lineas(_e['est'][4]['lectura'])[:_ct[j_]] for j_ in range(5)), _n + ': cada paso conserva las líneas de los anteriores')
        ok2(_e['run'] == sum(4000 + 2500*(c_ - (_ct[j_ - 1] if j_ else 0)) for j_, c_ in enumerate(_ct)), _n + ': duración según las líneas nuevas de cada paso')
        _nl = _lee(_lineas(_e['est'][4]['lectura']), _ENVS, _n + ' lectura'); ok2(_nl >= (3 if _n == 'det3-idea' else 18), _n + ': igualdades evaluadas en la lectura: %d' % _nl)
        _lab = dict((l_[0], l_[1]) for l_ in _e['labels']); _nr = _c02[1]
        for j_ in range(1, 6): _trozos(_lab['R%d' % j_], _ENVS, _n + ' registro R%d' % j_)
        # corrección del revisor (punto 6): en det3-num la suma del paso 5 va en dos filas del registro, una operación en cada una; det3-idea no lleva segunda fila
        ok2(('R6' in _lab) == (_n == 'det3-num'), _n + ': segunda fila del paso 5 del registro solo en la escena con números')
        if _n == 'det3-num':
            ok2(_lab['R5'] == '24+10+(-12)=34+(-12)' and _lab['R6'] == '34+(-12)=22' and all(_lab['R%d' % j_].count('=') <= (1 if j_ >= 5 else 2) for j_ in range(1, 7)), 'det3-num: la suma del paso 5 queda en dos filas, una operación (un signo igual) en cada una')
            _trozos(_lab['R6'], _ENVS, _n + ' registro R6'); ok2(24 + 10 + (-12) == 34 + (-12) and 34 + (-12) == 22, 'det3-num: las dos filas del paso 5, a mano')
            ok2(all((s_['labs'].get('R6') is not None) == (j_ == 4) for j_, s_ in enumerate(_e['est'])), 'det3-num: la segunda fila del paso 5 aparece solo en el paso 5')
            # la segunda fila cabe en el lienzo: su centro queda a más de 12 px del borde de abajo (lienzo de prueba de 340 px de ancho)
            ok2(_e['est'][4]['labs']['R6'][1] + 12 <= 340*_e['aspect'] and _e['est'][4]['labs']['R6'][1] - _e['est'][4]['labs']['R5'][1] >= 20, 'det3-num: la segunda fila del paso 5 cabe en el lienzo y no se encima con la primera')
        ok2(_c02[1] - _nr >= (3 if _n == 'det3-idea' else 8), _n + ': igualdades evaluadas en el registro')
        for j_, s_ in enumerate(_e['est']):
            _frases(s_['txt'], _n)
            ok2(all(s_['labs'].get('R%d' % m_) is not None for m_ in range(1, j_ + 2)) and all(s_['labs'].get('R%d' % m_) is None for m_ in range(j_ + 2, 6)), _n + ': el registro acumula una fila por paso')
            ok2(all(s_['labs'].get('N%d' % m_) is not None for m_ in range(2, min(j_ + 1, 4) + 1)) and all(s_['labs'].get(i_) is not None for i_ in ['Q', 'PS', 'f1', 'f2', 'f3', 'c1', 'c2', 'c3'] + ['M%d' % m_ for m_ in range(9)]), _n + ': aportes, pregunta, filas, columnas y entradas quedan a la vista en cada paso')
            ok2(s_['din']['PS'] == '\\small\\text{paso }%d\\text{ de }5' % (j_ + 1) and (s_['labs'].get('F') is not None) == (j_ == 4), _n + ': contador de pasos como fórmula; la respuesta aparece en el paso 5')
        ok2([r_['k'] for r_ in _e['rec']] == sorted(r_['k'] for r_ in _e['rec']) and set(r_['k'] for r_ in _e['rec']) == {1, 2, 3, 4, 5} and _e['rec'][-1]['u'] == 1 and _e['rec'][0]['u'] == 0, _n + ': la reproducción pasa por los cinco pasos en orden y termina completa')
        for k_ in range(1, 6):
            ms = [r_ for r_ in _e['rec'] if r_['k'] == k_]; quieto = sum(1 for r_ in ms if r_['u'] == 1)*_e['run']/1000
            ok2(quieto >= 0.55*(len(ms)*_e['run']/1000) and quieto >= 5500, _n + ': el paso %d queda quieto menos de 5,5 s' % k_)
    _e = _esc['det3-vol']; ok2(_e['run'] == 26000 and len(_e['est']) == 46, 'det3-vol: duración y 46 posiciones del deslizador')
    for s_ in _e['est'] + _e['rec']:
        hc_ = round(s_['h']*100); hh_ = Fr(hc_, 100); ls_ = _lineas(s_['lectura']); nl_ = _lee(ls_, [dict(h=hh_)], 'det3-vol h=%s' % hh_)
        ok2(len(ls_) == 30 and nl_ >= 24, 'det3-vol: lectura de 30 líneas con al menos 24 igualdades evaluadas (h = %s): %d' % (hh_, nl_))
        # segundo revisor (E1): la última línea da el determinante con dos columnas cambiadas de lugar, −4h, y ya no dice «al revés, cambia»
        ok2(ls_[29] == '\\text{con dos columnas cambiadas de lugar: }' + ('0' if hc_ == 0 else ('%.2f' % float(-4*hh_)).replace('.', '{,}')) and -4*hh_ == det3([[1, 2, Fr(1, 2)], [2, 0, Fr(1, 2)], [0, 0, hh_]]) == det3([[2, Fr(1, 2), 1], [0, Fr(1, 2), 2], [0, hh_, 0]]) == det3([[Fr(1, 2), 1, 2], [Fr(1, 2), 2, 0], [hh_, 0, 0]]), 'det3-vol: última línea de la lectura, determinante con dos columnas cambiadas de lugar (h = %s): %s' % (hh_, ls_[29]))
        ok2(('h=' + ('%.2f' % float(hh_)).replace('.', '{,}').replace('-0{,}00', '0{,}00')) in ls_[1], 'det3-vol: la lectura usa el mismo h redondeado que la figura (h = %s): %s' % (hh_, ls_[1]))
        cl_ = 'determinante }0' if hc_ == 0 else ('signo }+' if hc_ > 0 else 'signo }-'); fr_ = 'Determinante cero' if hc_ == 0 else ('Determinante positivo' if hc_ > 0 else 'Determinante negativo')
        ok2(cl_ in ls_[28] and ls_[25].startswith('|h|=') and ls_[26].startswith('=') and sum(1 for t_ in s_['txt'] if t_.startswith(fr_)) == 1 and sum(1 for t_ in s_['txt'] if t_.startswith('Determinante')) == 1, 'det3-vol: dibujo, clasificación y lectura dicen lo mismo (h = %s)' % hh_)
        _frases(s_['txt'], 'det3-vol')
        for id_ in ('VA', 'VV'): _trozos(s_['din'][id_].replace('|h|=', '|%s|=' % ('(%s)' % float(hh_) if hh_ < 0 else float(hh_))).replace('.', '{,}'), [dict(h=hh_)], 'det3-vol rótulo ' + id_)
        ok2(s_['din']['VV'].endswith('=' + ('%.2f' % float(4*abs(hh_))).replace('.', '{,}')) and ('=' + ('%.2f' % float(abs(hh_))).replace('.', '{,}')) in s_['din']['VA'] and ('%.2f' % float(4*hh_)).replace('.', '{,}').replace('-0{,}00', '0{,}00') in s_['pie'], 'det3-vol: altura, volumen y pie con los valores exactos (h = %s)' % hh_)
    for s_ in _e['est']: ok2(all(s_['labs'].get(i_) is not None for i_ in ('PU', 'PV', 'PW', 'AX', 'AY', 'AZ', 'AO', 'BA', 'CH', 'AH', 'VW', 'VA', 'VV', 'QS', 'gz-2', 'gz-1', 'gz1', 'gz2', 'gz3', 'SU', 'gx1', 'gx2', 'gx3', 'gx4', 'gy1', 'gy2')), 'det3-vol: ejes con su escala, suelo rotulado, coordenadas de u y v, base, marca h, cota de altura y valores quedan siempre a la vista')
    for s_ in _e['est']: ok2(s_['labs']['CH'][0] - s_['labs']['AH'][0] >= 40 and abs(s_['labs']['CH'][0] - s_['labs']['PW'][0]) + abs(s_['labs']['CH'][1] - s_['labs']['PW'][1]) >= 18, 'det3-vol: la letra h queda separada de la cota de altura y de su rótulo')
    # correcciones del revisor (punto 2 y rótulos): franja de tres líneas, sin «con signo»; rótulos que no se enciman ni se cortan
    for s_ in _e['est'] + _e['rec']:
        ok2(s_['txt'].count('el volumen es el valor absoluto') == 1 and s_['txt'].count('del determinante: área de la base por altura.') == 1 and s_['txt'].count('El signo vale con el orden') == 1 and s_['din']['QS'] == '\\small\\vec u,\\ \\vec v,\\ \\vec w', 'det3-vol: la franja dice que el volumen es el valor absoluto del determinante y que el signo vale con el orden u, v, w (h = %s)' % s_['h'])
    def _caja(s_, id_, w_, h_, ax_=-50): x_, y_ = s_['labs'][id_]; return (x_ + w_*ax_/100.0, y_ - h_/2.0, x_ + w_*(100 + ax_)/100.0, y_ + h_/2.0)
    def _libre(a_, b_): return a_[2] <= b_[0] or b_[2] <= a_[0] or a_[3] <= b_[1] or b_[3] <= a_[1]
    for s_ in _e['est']:
        hh_ = s_['h']; w_ = _caja(s_, 'PW', 17, 17)
        # medidas de los rótulos tomadas de las capturas (px): letra de w 17 × 17; marca 1 del eje y 13 × 16; O 18 × 16; marca 1 del eje x 13 × 16; «altura |h|» en dos renglones, 36 px de ancho, alineado a la derecha
        if hh_ > -0.35: ok2(_libre(w_, _caja(s_, 'gy1', 13, 16)) and _libre(w_, _caja(s_, 'AO', 18, 16, -100)) and _libre(w_, _caja(s_, 'gx1', 13, 16)) and _libre(w_, _caja(s_, 'CH', 16, 16)), 'det3-vol: la letra de w no se encima con la marca 1 del eje y, con la O, con la marca 1 del eje x ni con la letra h (h = %s)' % hh_)
        ok2(_libre(_caja(s_, 'CH', 16, 16), _caja(s_, 'AO', 18, 16, -100)), 'det3-vol: la letra h no se encima con la O (h = %s)' % hh_)
        # a 390 px el lienzo mide 298 px: el origen queda a 3,1/8,3 de ese ancho y el rótulo de la altura no puede salirse por la izquierda
        ok2(298*3.1/8.3 - (340*3.1/8.3 - s_['labs']['AH'][0]) - 36 >= 4, 'det3-vol: «altura |h|» no se corta a la izquierda en un teléfono de 390 px')
        ok2(s_['labs']['AX'][0] >= 340*(4.875 + 3.1)/8.3 and s_['labs']['AX'][0] + 7 <= 340, 'det3-vol: la letra x queda más allá del cuerpo (que llega hasta 4,875) y dentro del lienzo')
    ok2(_e['world']['y1'] == 5.7 and abs(_e['aspect'] - 11.2/8.3) < 1e-12 and 340*_e['aspect']*(5.7 - 3.45)/11.2 - 8 >= 68, 'det3-vol: la franja de tres líneas (68 px) no tapa la letra z del eje')
    _rec = _e['rec']; _z = [r_['p'] for r_ in _rec if r_['h'] == 0]
    ok2(_rec[0]['h'] == 2.5 and _rec[-1]['h'] == -2 and all(_rec[j_]['h'] >= _rec[j_ + 1]['h'] for j_ in range(1000)) and len(_z) >= 240 and min(_z) <= 0.38 and max(_z) >= 0.62 and (max(_z) - min(_z))*_e['run'] >= 6000, 'det3-vol: la reproducción baja de 2,5 a −2, pasa exactamente por h = 0 y se detiene ahí al menos 6 s')
    ok2(max(abs(_rec[j_]['h'] - _rec[j_ + 1]['h']) for j_ in range(1000)) < 0.012, 'det3-vol: h avanza sin saltos')
    ok2(all(0 < len(l_) <= 45 for l_ in _re2.findall(r"dtQue\(S, '([^']*)', '([^']*)'\)", _s02)[0]) and all(0 < len(l_) <= 45 for m_ in _re2.findall(r"que:\['([^']*)', '([^']*)'\]", _s02) for l_ in m_), 'franjas «Qué muestra» de 45 caracteres o menos por línea')
ok2('con signo: base por altura' not in _s02 and 'el determinante es el volumen' not in _s02 and len('El signo vale con el orden') <= 45 and _s02.count('dtQue(') == 2 and _s02.count('dtPasos(') == 2 and _s02.count('oaRegF(') == 1 and _s02.count("OA.scene('det3-") == 3 and 'fillText(\'paso' not in _s02, 'escenas: franja, lectura con dtPasos y registro con frases')
# Tercer revisor independiente (1-dic): salvedad del cuerpo aplastado, «usa el producto cruz», respuesta de det3-idea como afirmación en dos renglones,
# paso de tres coordenadas a dos, términos y lecturas en su primera aparición, y «sumar el opuesto de un número es restar ese número» al sumar los aportes con letras.
ok2('Cuando las tres flechas no quedan en un mismo plano' in _h02 and 'si las tres flechas quedan en un mismo plano, el cuerpo se aplasta: no hay cuerpo de seis caras, y el volumen es \\(0\\)' in _h02 and 'Las tres flechas son tres de las doce aristas' not in _h02, 'revisor 3 (1): salvedad de las tres flechas en un mismo plano')
ok2('la demostración necesita' not in _h02 and 'la demostración que se da en las hojas de vectores usa el <b>producto cruz</b>' in _h02 and 'la demostración que se da ahí usa el producto cruz' in _h02 and 'No es el único camino para demostrarlo' in _h02, 'revisor 3 (2): la demostración usa el producto cruz, no lo necesita')
ok2('Ahí las flechas son' not in _h02 and 'de \\(\\vec u=(2,0,0)\\) queda \\((2,0)\\), y de \\(\\vec v=(1,2,0)\\) queda \\((1,2)\\)' in _h02 and 'de \\((40,0,0)\\) queda \\((40,0)\\), y de \\((10,30,0)\\) queda \\((10,30)\\)' in _h02 and _h02.count('En el suelo la tercera coordenada vale \\(0\\) y se deja fuera; quedan las dos primeras') == 2, 'revisor 3 (P5): de tres coordenadas a dos, con las flechas completas al lado')
ok2(_h02.index('Una <b>cara</b> de la caja es') < _h02.index('donde se juntan dos caras') and _h02.index('(una <b>expresión</b> es un grupo de números y letras unidos por operaciones') < _h02.index('data-scene="det3-idea"') and _h02.index('<b>Demostrar</b> algo es mostrar con razones') < _h02.index('donde se puede comprobar') and _h02.index('<b>Comprobar</b> es otra cosa') < _h02.index('donde se puede comprobar'), 'revisor 3 (P10): cara, expresión, demostrar y comprobar se explican en su primer uso')
ok2(_h02.index('una letra o un número junto a un paréntesis se multiplica por todo el paréntesis') < _h02.index('data-scene="det3-idea"') and '<li>\\(a(ei-fh)\\): una letra o un número junto a un paréntesis' in _h02 and _h02.count('por, paréntesis,') >= 8 and _h02.index('\\(x\\,(x-1)\\) se lee') < _h02.index('Se suman los tres aportes</b> y se distribuye') and _h02.index('\\(-2(x+1)\\) se lee «menos \\(2\\) por, paréntesis') < _h02.index('(x-2)(x+1)&=x(x+1)-2(x+1)') and _h02.index('\\(\\Longrightarrow\\), que se lee «entonces»') < _h02.index('data-scene="det3-idea"') and _h02.index('El paréntesis de \\((-5)\\) solo separa') < _h02.index('<b>Entrada \\(3\\)</b>'), 'revisor 3 (P10): letra o número junto a un paréntesis, flecha doble y paréntesis de un negativo, leídos en su primer uso y en la lista de símbolos')
ok2('\\begin{gathered}' not in _h02 and '\\det A&=a(ei-fh)+\\left(-b(di-fg)\\right)\\\\ &\\quad+c(dh-eg)' in _h02 and _h02.count('\\text{sumar el opuesto de un número}}\\\\[-2pt] &\\ \\ {\\small \\text{es restar ese número') >= 2 and 'sumar el opuesto de un número es restar ese número: por eso en la fórmula queda escrito' in _h02 and "h2L('sumar el opuesto de un número', '\\\\det A=a(ei-fh)-b(di-fg)+c(dh-eg)') + '\\\\\\\\[-3pt]&\\\\qquad{\\\\small\\\\text{es restar ese número}}'" in _s02, 'revisor 3 (P6): al sumar los aportes con letras se dice que sumar el opuesto es restar (hoja y lectura de det3-idea)')
for _env in _ENVS: ok2(_env['a']*(_env['e']*_env['i'] - _env['f']*_env['h']) + (-_env['b']*(_env['d']*_env['i'] - _env['f']*_env['g'])) + _env['c']*(_env['d']*_env['h'] - _env['e']*_env['g']) == _d3x([[_env['a'], _env['b'], _env['c']], [_env['d'], _env['e'], _env['f']], [_env['g'], _env['h'], _env['i']]]), 'revisor 3 (P6): suma de los tres aportes, a mano')
if _esc:
    _li = dict((l_[0], l_[1]) for l_ in _esc['det3-idea']['labels']); _ln = dict((l_[0], l_[1]) for l_ in _esc['det3-num']['labels'])
    ok2(_li['F'] == '\\small\\Longrightarrow\\ \\det A=a(ei-fh)' and _li['F2'] == '\\small{}-\\,b(di-fg)+c(dh-eg)' and _ln['F'] == '\\Longrightarrow\\ \\det A=22' and 'F2' not in _ln, 'revisor 3 (3): tras la flecha va una afirmación, «det A = …», partida en dos rótulos en det3-idea')
    for _env in _ENVS: ok2(_ev('a(ei-fh)' + _li['F2'].replace('\\small{}', ''), _env) == _d3x([[_env['a'], _env['b'], _env['c']], [_env['d'], _env['e'], _env['f']], [_env['g'], _env['h'], _env['i']]]), 'revisor 3 (3): los dos rótulos de la respuesta, juntos, dan el determinante')
    for j_, s_ in enumerate(_esc['det3-idea']['est']):
        ok2((s_['labs'].get('F2') is not None) == (j_ == 4), 'det3-idea: el segundo renglón de la respuesta aparece solo en el paso 5')
    _s5 = _esc['det3-idea']['est'][4]['labs']
    # lienzo de prueba de 340 px: el segundo renglón queda 14 px o más bajo el primero y 14 px o más sobre los nombres de las columnas
    ok2(_s5['F2'][1] - _s5['F'][1] >= 14 and _s5['c1'][1] - _s5['F2'][1] >= 14 and _s5['F2'][0] > _s5['F'][0] and _s5['F'][1] == _s5['Q'][1], 'det3-idea: los dos renglones de la respuesta no se enciman entre sí ni con los nombres de las columnas')
print('H02 v008: %d comprobaciones (%d igualdades leídas de la hoja y de las escenas), %d errores' % (_c02[0], _c02[1], len(set(m_ for m_ in err if m_.startswith('H02 v008')))))
for m_ in sorted(set(m_ for m_ in err if m_.startswith('H02 v008')))[:40]: print('   ·', m_)
# <<< H02 v008
print('Lote 28 H01–H11: sin errores' if not err else 'ERRORES: ' + '; '.join(sorted(set(err)))); sys.exit(1 if err else 0)
