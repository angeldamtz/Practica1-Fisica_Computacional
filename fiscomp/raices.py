
def newton(f, df, x0, kmax=100, tol=1e-8):
    """Método de Newton-Raphson.

    Regresa (raiz, iteraciones).
    Si no converge, regresa (None, kmax).
    """
    x = x0

    for k in range(1, kmax + 1):
        y = f(x)
        dy = df(x)

        if abs(dy) == 0:
            return None, k

        x1 = x - y / dy

        if abs(x1 - x) < tol:
            return x1, k

        x = x1

    return None, kmax


def ridders(f, a, b, kmax=100, tol=1e-8):
    fa = f(a)
    fb = f(b)

    if fa * fb > 0:
        raise ValueError("El intervalo no tiene cambio de signo")

    for _ in range(kmax):
        m = (a + b) / 2
        fm = f(m)

        if abs(fm) < tol or abs(b - a) < tol:
            return m

        try:
            s = (fm**2 - fa*fb)**0.5
        except OverflowError:
            raise ValueError("Desbordamiento numérico en Ridders")

        if s == 0:
            return m

        x = m + (m - a) * (fa - fb) / (2*s)
        fx = f(x)

        if abs(fx) < tol:
            return x

        if fm * fx < 0:
            a, fa = m, fm
            b, fb = x, fx
        elif fa * fx < 0:
            b, fb = x, fx
        else:
            a, fa = x, fx

    return (a + b) / 2