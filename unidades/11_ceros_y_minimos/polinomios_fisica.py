from fiscomp.raices import newton, ridders
from polinomios import horner, raices_por_deflacion, raices_companera
from fiscomp.algebra_lineal import metodo_qr
from fiscomp.matrices import Matrix
from fiscomp.funciones_especiales import coseno, raiz_cuadrada, PI

# ============================================================
# Ejercicio 1: Polinomios de Hermite
# ============================================================

def hermite(n, x):
    if n == 0:
        return 1.0, 0.0
    if n == 1:
        return 2*x, 2.0

    h0 = 1.0
    h1 = 2*x
    for j in range(1, n):
        h2 = 2*x*h1 - 2*j*h0
        h0, h1 = h1, h2
    return h1, 2*n*h0


def cotas_hermite(n):
    inferiores = []
    superiores = []
    s = (-1)**n
    for i in range(n // 2):
        inferiores.append(PI*(4*i + 3 - s)/(4*raiz_cuadrada(2*n + 1)))
        superiores.append((4*i + 6 - s)/raiz_cuadrada(2*n + 1))
    return inferiores, superiores


def raices_hermite(n):
    inf, sup = cotas_hermite(n)
    positivas = []
    for i in range(n // 2):
        b = inf[i+1] if i+1 < len(inf) else sup[i]
        raiz = ridders(lambda x: hermite(n, x)[0], inf[i], b)
        positivas.append(raiz)
    raices = [-x for x in reversed(positivas)]
    if n % 2:
        raices.append(0.0)
    raices.extend(positivas)
    return raices


def coeficientes_hermite(n):
    c0 = [1.0]
    if n == 0:
        return c0
    c1 = [0.0, 2.0]
    if n == 1:
        return c1
    for j in range(1, n):
        nuevos = [0.0]*(len(c1)+1)
        for k, c in enumerate(c1):
            nuevos[k+1] += 2*c
        for k, c in enumerate(c0):
            nuevos[k] -= 2*j*c
        c0, c1 = c1, nuevos
    return c1


# ============================================================
# Ejercicio 2: Van der Waals para metano
# Constantes en las unidades de la práctica
# ============================================================

R = 0.082057
a = 2.283
b = 0.04278


def coeficientes_van_der_waals(P, T):
    return [-a*b, a, -(P*b + R*T), P]


def volumenes_van_der_waals(P, T):
    raices = raices_por_deflacion(coeficientes_van_der_waals(P, T))
    reales = [z.real for z in raices
              if abs(z.imag) < 1e-8*max(1.0, abs(z.real))]
    return sorted(reales)


def punto_critico():
    Tc = 8*a/(27*R*b)
    Pc = a/(27*b*b)
    vc = 3*b
    return Tc, Pc, vc


# ============================================================
# Ejercicio 3: Punto de Lagrange L1
# ============================================================

def coeficientes_l1(mu):
    return [-mu, 2*mu, -mu, 3-2*mu, -(3-mu), 1.0]


def distancia_l1(mu):
    raices = raices_por_deflacion(coeficientes_l1(mu))
    candidatas = [z.real for z in raices
                  if abs(z.imag) < 1e-8*max(1.0, abs(z.real))
                  and 0 < z.real < 1]
    if len(candidatas) != 1:
        raise ValueError("No se encontró una única raíz real entre 0 y 1")
    return candidatas[0]


# ============================================================
# Ejercicio 4: Cadena de masas y resortes
# ============================================================

def polinomio_cadena(N, lam):
    d0 = 1.0
    if N == 0:
        return d0
    d1 = 2-lam
    if N == 1:
        return d1
    for j in range(2, N+1):
        d2 = (2-lam)*d1-d0
        d0, d1 = d1, d2
    return d1


def matriz_cadena(N):
    datos = [[0.0 for j in range(N)] for i in range(N)]
    for i in range(N):
        datos[i][i] = 2.0
        if i > 0:
            datos[i][i-1] = -1.0
        if i < N-1:
            datos[i][i+1] = -1.0
    return Matrix(datos)


def eigenvalores_cadena(N):
    pasos = max(400, 20*(N+1)**2)
    xs = [4*i/pasos for i in range(pasos+1)]
    raices = []
    x0 = xs[0]
    y0 = polinomio_cadena(N, x0)
    for x1 in xs[1:]:
        y1 = polinomio_cadena(N, x1)
        if y0*y1 < 0:
            raices.append(ridders(lambda x: polinomio_cadena(N, x), x0, x1))
        elif y1 == 0 and 0 < x1 < 4:
            raices.append(x1)
        x0, y0 = x1, y1
    # quitar duplicados por si una raíz cae justo en un nodo de la malla
    limpias = []
    for r in sorted(raices):
        if not limpias or abs(r-limpias[-1]) > 1e-8:
            limpias.append(r)
    return limpias


def coeficientes_cadena(N):
    d0 = [1.0]
    if N == 0:
        return d0
    d1 = [2.0, -1.0]
    if N == 1:
        return d1
    for j in range(2, N+1):
        nuevos = [0.0]*(len(d1)+1)
        for k, c in enumerate(d1):
            nuevos[k] += 2*c
            nuevos[k+1] -= c
        for k, c in enumerate(d0):
            nuevos[k] -= c
        d0, d1 = d1, nuevos
    return d1


# ============================================================
# Bloque principal: tablas y comparaciones solicitadas
# ============================================================

if __name__ == "__main__":
    print("EJERCICIO 1: HERMITE")
    for n in (1, 2, 5, 10, 20):
        try:
            raices = raices_hermite(n)
            print(f"n={n:2d}  raiz mayor={max(raices):.10g}  borde clasico={raiz_cuadrada(2*n+1):.10g}")
        except ValueError as e:
            print(f"n={n}: {e}")

    print("\nNewton desde puntos medios, n=10:")
    inf, sup = cotas_hermite(10)
    for i in range(len(inf)):
        x0 = (inf[i]+sup[i])/2
        try:
            r = newton(lambda x: hermite(10, x)[0],
           lambda x: hermite(10, x)[1], x0)
            print(f"raiz inicial {i}: Newton llega a {r}")
        except Exception as e:
            print(f"raiz inicial {i}: fallo {e}")

    n = 1
    while n < 100:
        try:
            raices_hermite(n)
            n += 1
        except ValueError:
            print(f"raices_hermite deja de funcionar en n={n}")
            break

    print("\nComparación Hermite n=6 (Ridders / matriz compañera):")
    rh = raices_hermite(6)
    rc = raices_companera(coeficientes_hermite(6), desplazamiento=5.0)
    print("Ridders:", rh)
    print("Compañera:", rc)

    print("\nEJERCICIO 2: VAN DER WAALS")
    for T in (150, 300):
        c = coeficientes_van_der_waals(10, T)
        print(f"T={T} K, P=10 atm")
        print("coeficientes:", c)
        print("raíces reales por deflación:", volumenes_van_der_waals(10, T))
        try:
            print("raíces matriz compañera:", raices_companera(c, desplazamiento=1.0))
        except Exception as e:
            print("matriz compañera:", e)
        if T == 300:
            print("gas ideal RT/P:", R*T/10)

    Tc, Pc, vc = punto_critico()
    print(f"\nPunto crítico: Tc={Tc}, Pc={Pc}, vc={vc}")
    for delta in (0, 1e-9, -1e-6, 1e-6, 1e-3):
        P = Pc*(1+delta)
        roots = raices_por_deflacion(coeficientes_van_der_waals(P, Tc))
        print(f"delta={delta}: raíces={roots}")
        print("distancias relativas a vc:", [abs(z-vc)/vc for z in roots],
              " |delta|^(1/3)=", abs(delta)**(1/3) if delta else 0.0)

    print("\nEJERCICIO 3: L1")
    for nombre, mu, D in (("Tierra-Luna", 0.01215, 384400),
                          ("Sol-Tierra", 3.003e-6, 1.496e8)):
        roots = raices_por_deflacion(coeficientes_l1(mu))
        x = distancia_l1(mu)
        hill = (mu/3)**(1/3)
        print(nombre, "raíces:", roots)
        print(f"x_L1={x:.12g}, distancia={x*D:.8g} km, Hill={hill:.12g}, error relativo={abs(x-hill)/x:.8g}")

    print("\nEJERCICIO 4: CADENA")
    for N in (10, 25):
        exactos = [2-2*coseno(j*PI/(N+1)) for j in range(1, N+1)]
        ridders_roots = eigenvalores_cadena(N)
        print(f"N={N}")
        print("Exactos:", exactos)
        print("Ridders:", ridders_roots)
        try:
            print("QR:", metodo_qr(matriz_cadena(N), iteraciones=5000))
        except Exception as e:
            print("QR:", e)

    print("\nCoeficientes y evaluación para N=10,20,40:")
    for N in (10, 20, 40):
        c = coeficientes_cadena(N)
        exactos = [2-2*coseno(j*PI/(N+1)) for j in range(1, N+1)]
        max_rec = max(abs(polinomio_cadena(N, x)) for x in exactos)
        max_horner = max(abs(horner(c, x)[0]) for x in exactos)
        print(f"N={N}: max|coef|={max(abs(x) for x in c):.5g}, max recurrencia={max_rec:.5g}, max Horner={max_horner:.5g}")
