"""Polinomios y sus ceros, escritos desde cero."""

from fiscomp.algebra_lineal import menos_lambda_identidad, metodo_qr
from fiscomp.funciones_especiales import PI, coseno
from fiscomp.matrices import Matrix
from fiscomp.raices import newton


def horner(c, x):
    p = 0.0
    dp = 0.0
    for ck in reversed(c):
        dp = dp * x + p
        p = p * x + ck
    return p, dp


def coeficientes_desde_raices(raices):
    c = [1]
    for r in raices:
        c = [0] + c
        for k in range(len(c) - 1):
            c[k] = c[k] - r * c[k + 1]
    return c


def deflacion(c, a):
    n = len(c) - 1
    q = [0.0] * n
    q[n - 1] = c[n]
    for k in range(n - 1, 0, -1):
        q[k - 1] = c[k] + a * q[k]
    return q


def raices_por_deflacion(c, x0=0.5 + 0.5j, kmax=200, tol=1e-8):
    raices = []
    q = c[:]
    while len(q) > 2:
        r, k = newton(
            lambda x, q=q: horner(q, x)[0],
            lambda x, q=q: horner(q, x)[1],
            x0, kmax=kmax, tol=tol
        )
        if r is None:
            raise ArithmeticError(
                f"Newton no convergió en {kmax} iteraciones"
            )
        raices.append(r)
        q = deflacion(q, r)
    raices.append(-q[0] / q[1])
    return raices


def legendre(n, x):
    if n == 0:
        return 1.0, 0.0
    if n == 1:
        return x, 1.0

    p_anterior, p_actual = 1.0, x

    for j in range(1, n):
        p_siguiente = (
            (2 * j + 1) * x * p_actual - j * p_anterior
        ) / (j + 1)
        p_anterior, p_actual = p_actual, p_siguiente

    derivada = n * (p_anterior - x * p_actual) / (1.0 - x**2)
    return p_actual, derivada


def raices_legendre(n, kmax=200, tol=1e-8):
    raices = [0.0] * n

    for i in range(n // 2):
        x0 = coseno(PI * (4 * i + 3) / (4 * n + 2))

        raiz, k = newton(
            lambda x: legendre(n, x)[0],
            lambda x: legendre(n, x)[1],
            x0, kmax=kmax, tol=tol
        )

        if raiz is None:
            raise ArithmeticError(
                f"Newton no convergió para la raíz {i} de P_{n}"
            )

        raices[i] = -raiz
        raices[n - 1 - i] = raiz

    return raices


def coeficientes_legendre(n):
    p_anterior, p_actual = [1.0], [0.0, 1.0]

    if n == 0:
        return p_anterior

    for j in range(1, n):
        x_por_p = [0.0] + p_actual
        p_anterior_largo = p_anterior + [0.0, 0.0]

        p_siguiente = [
            ((2 * j + 1) * a - j * b) / (j + 1)
            for a, b in zip(x_por_p, p_anterior_largo)
        ]

        p_anterior, p_actual = p_actual, p_siguiente

    return p_actual


def matriz_companera(c):
    n = len(c) - 1
    C = [[0.0] * n for _ in range(n)]

    for i in range(n - 1):
        C[i][i + 1] = 1.0

    for j in range(n):
        C[n - 1][j] = 0.0 - c[j] / c[n]

    return Matrix(C)


def raices_companera(c, desplazamiento=0.0, kmax=1000):
    C = matriz_companera(c)
    s = desplazamiento
    eigenvalores = metodo_qr(Matrix(menos_lambda_identidad(C, s)))
    return sorted(lam + s for lam in eigenvalores)