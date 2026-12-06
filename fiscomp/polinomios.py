from math import sqrt
from fiscomp.raices import newton, ridders
from fiscomp.polinomios import horner, raices_por_deflacion, raices_companera
from fiscomp.algebra_lineal import metodo_qr
from fiscomp.matrices import Matrix
from fiscomp.funciones_especiales import coseno, PI


# ============================================================
# EJERCICIO 1: POLINOMIOS DE HERMITE
# ============================================================

def hermite(n, x):
    if n == 0:
        return 1.0, 0.0

    if n == 1:
        return 2*x, 2.0

    h_anterior = 1.0
    h_actual = 2*x

    for j in range(1, n):
        h_siguiente = 2*x*h_actual - 2*j*h_anterior
        h_anterior, h_actual = h_actual, h_siguiente

    derivada = 2*n*h_anterior
    return h_actual, derivada


def cotas_hermite(n):
    inferiores = []
    superiores = []

    for i in range(n//2):
        inferior = PI*(4*i + 3 - (-1)**n)/(4*sqrt(2*n+1))
        superior = (4*i + 6 - (-1)**n)/sqrt(2*n+1)

        inferiores.append(inferior)
        superiores.append(superior)

    return inferiores, superiores


def raices_hermite(n):
    inferiores, superiores = cotas_hermite(n)
    positivas = []

    for i in range(len(inferiores)):
        a = inferiores[i]

        if i < len(inferiores)-1:
            b = inferiores[i+1]
        else:
            b = superiores[i]

        raiz = ridders(lambda x: hermite(n, x)[0], a, b)
        positivas.append(raiz)

    raices = [-x for x in reversed(positivas)]

    if n % 2 == 1:
        raices.append(0.0)

    raices.extend(positivas)

    return raices


def coeficientes_hermite(n):
    anterior = [1.0]

    if n == 0:
        return anterior

    actual = [0.0, 2.0]

    for j in range(1, n):
        nuevos = [0.0]*(len(actual)+1)

        for k, c in enumerate(actual):
            nuevos[k+1] += 2*c

        for k, c in enumerate(anterior):
            nuevos[k] -= 2*j*c

        anterior, actual = actual, nuevos

    return actual


# ============================================================
# EJERCICIO 2: VAN DER WAALS
# ============================================================

# Constantes del metano
R = 0.082057
a = 2.283
b = 0.04278


def coeficientes_van_der_waals(P, T):
    return [-a*b, a, -(P*b + R*T), P]


def volumenes_van_der_waals(P, T):
    c = coeficientes_van_der_waals(P, T)
    raices = raices_por_deflacion(c)

    reales = []

    for r in raices:
        if abs(r.imag) < 1e-8*max(1.0, abs(r)):
            reales.append(r.real)

    return sorted(reales)


def punto_critico():
    Tc = 8*a/(27*R*b)
    Pc = a/(27*b*b)
    vc = 3*b

    return Tc, Pc, vc


# ============================================================
# EJERCICIO 3: PUNTO DE LAGRANGE L1
# ============================================================

def coeficientes_l1(mu):
    return [
        -mu,
        2*mu,
        -mu,
        3-2*mu,
        -(3-mu),
        1.0
    ]


def distancia_l1(mu):
    raices = raices_por_deflacion(coeficientes_l1(mu))

    for r in raices:
        if abs(r.imag) < 1e-8 and 0 < r.real < 1:
            return r.real

    raise ValueError("No se encontró la raíz real de L1 entre 0 y 1")


# ============================================================
# EJERCICIO 4: CADENA DE MASAS Y RESORTES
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
    K = [[0.0]*N for _ in range(N)]

    for i in range(N):
        K[i][i] = 2.0

        if i > 0:
            K[i][i-1] = -1.0

        if i < N-1:
            K[i][i+1] = -1.0

    return Matrix(K)


def eigenvalores_cadena(N):
    pasos = max(400, 20*(N+1)**2)
    dx = 4.0/pasos

    raices = []

    # Para N impar, lambda=2 es raíz exacta.
    if N % 2 == 1:
        raices.append(2.0)

    x_anterior = 0.0
    f_anterior = polinomio_cadena(N, x_anterior)

    for i in range(1, pasos+1):
        x = i*dx
        f = polinomio_cadena(N, x)

        if f_anterior*f < 0:
            raiz = ridders(
                lambda z: polinomio_cadena(N, z),
                x_anterior,
                x
            )
            raices.append(raiz)

        x_anterior = x
        f_anterior = f

    raices.sort()

    # Evita duplicados por redondeo.
    resultado = []

    for r in raices:
        if not resultado or abs(r-resultado[-1]) > 1e-8:
            resultado.append(r)

    return resultado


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
# BLOQUE PRINCIPAL
# ============================================================

if __name__ == "__main__":

    print("EJERCICIO 1: HERMITE")

    for n in (1, 2, 5, 10, 20):
        try:
            raices = raices_hermite(n)
            print(
                f"n={n}  raiz mayor={max(raices)}  "
                f"borde clasico={sqrt(2*n+1)}"
            )
        except ValueError as e:
            print(f"n={n}: {e}")

    print("\nNewton desde puntos medios, n=10:")

    inf, sup = cotas_hermite(10)

    for i in range(len(inf)):
        x0 = (inf[i]+sup[i])/2

        try:
            r = newton(
                lambda x: hermite(10, x)[0],
                lambda x: hermite(10, x)[1],
                x0
            )
            print(f"Raiz inicial {i}: Newton llega a {r}")
        except Exception as e:
            print(f"Raiz inicial {i}: fallo {e}")

    n = 1

    while n < 100:
        try:
            raices_hermite(n)
            n += 1
        except ValueError:
            print(f"raices_hermite deja de funcionar en n={n}")
            break

    print("\nComparacion Hermite n=6:")

    rh = raices_hermite(6)
    rc = raices_companera(coeficientes_hermite(6), desplazamiento=5.0)

    print("Ridders:", rh)
    print("Companera:", rc)

    print("\nEJERCICIO 2: VAN DER WAALS")

    for T in (150, 300):
        c = coeficientes_van_der_waals(10, T)

        print(f"\nT={T} K, P=10 atm")
        print("Coeficientes:", c)
        print("Raices reales:", volumenes_van_der_waals(10, T))

        try:
            print("Matriz companera:", raices_companera(c, desplazamiento=1.0))
        except Exception as e:
            print("Matriz companera:", e)

        if T == 300:
            print("Gas ideal RT/P:", R*T/10)

    Tc, Pc, vc = punto_critico()

    print("\nPunto critico:")
    print("Tc =", Tc)
    print("Pc =", Pc)
    print("vc =", vc)

    for delta in (0, 1e-9, -1e-6, 1e-6, 1e-3):
        P = Pc*(1+delta)
        roots = raices_por_deflacion(coeficientes_van_der_waals(P, Tc))

        print(f"\ndelta={delta}")
        print("Raices:", roots)
        print("Distancias relativas a vc:", [abs(z-vc)/vc for z in roots])
        print("|delta|^(1/3):", abs(delta)**(1/3) if delta else 0.0)

    print("\nEJERCICIO 3: L1")

    for nombre, mu, D in (
        ("Tierra-Luna", 0.01215, 384400),
        ("Sol-Tierra", 3.003e-6, 1.496e8)
    ):
        roots = raices_por_deflacion(coeficientes_l1(mu))
        x = distancia_l1(mu)
        hill = (mu/3)**(1/3)

        print("\n", nombre)
        print("Raices:", roots)
        print("x_L1 =", x)
        print("Distancia en km =", x*D)
        print("Hill =", hill)
        print("Error relativo =", abs(x-hill)/x)

    print("\nEJERCICIO 4: CADENA")

    for N in (10, 25):
        exactos = [
            2-2*coseno(j*PI/(N+1))
            for j in range(1, N+1)
        ]

        ridders_roots = eigenvalores_cadena(N)

        print(f"\nN={N}")
        print("Exactos:", exactos)
        print("Ridders:", ridders_roots)

        try:
            print("QR:", metodo_qr(matriz_cadena(N), kmax=5000))
        except Exception as e:
            print("QR:", e)

    print("\nCoeficientes y evaluacion para N=10,20,40:")

    for N in (10, 20, 40):
        c = coeficientes_cadena(N)

        exactos = [
            2-2*coseno(j*PI/(N+1))
            for j in range(1, N+1)
        ]

        max_rec = max(abs(polinomio_cadena(N, x)) for x in exactos)
        max_horner = max(abs(horner(c, x)[0]) for x in exactos)

        print(f"\nN={N}")
        print("Coeficiente maximo:", max(abs(x) for x in c))
        print("Max recurrencia:", max_rec)
        print("Max Horner:", max_horner)


