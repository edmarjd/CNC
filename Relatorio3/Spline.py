def tridiag(x, y, n):
   
    e = [0.0] * (n + 1)
    f = [0.0] * (n + 1)
    g = [0.0] * (n + 1)
    r = [0.0] * (n + 1)

    # i = 1
    f[1] = 2 * (x[2] - x[0])
    g[1] = x[2] - x[1]
    r[1] = 6 / (x[2] - x[1]) * (y[2] - y[1])
    r[1] += 6 / (x[1] - x[0]) * (y[0] - y[1])

    # i = 2 .. n-2
    for i in range(2, n - 1):
        e[i] = x[i] - x[i - 1]
        f[i] = 2 * (x[i + 1] - x[i - 1])
        g[i] = x[i + 1] - x[i]
        r[i] = 6 / (x[i + 1] - x[i]) * (y[i + 1] - y[i])
        r[i] += 6 / (x[i] - x[i - 1]) * (y[i - 1] - y[i])

    e[n - 1] = x[n - 1] - x[n - 2]
    f[n - 1] = 2 * (x[n] - x[n - 2])
    r[n - 1] = 6 / (x[n] - x[n - 1]) * (y[n] - y[n - 1])
    r[n - 1] += 6 / (x[n - 1] - x[n - 2]) * (y[n - 2] - y[n - 1])

    return e, f, g, r


def decomp(e, f, g, n):
    for k in range(2, n + 1):
        e[k] = e[k] / f[k - 1]
        f[k] = f[k] - e[k] * g[k - 1]


def subst(e, f, g, r, n):
    x = [0.0] * (n + 1)
    # substituição progressiva
    x[1] = r[1]
    for k in range(2, n + 1):
        x[k] = r[k] - e[k] * x[k - 1]
    # substituição regressiva
    x[n] = x[n] / f[n]
    for k in range(n - 1, 0, -1):
        x[k] = (x[k] - g[k] * x[k + 1]) / f[k]
    return x


def interpol(x, y, n, d2x, xu):
    for i in range(1, n + 1):
        if x[i - 1] <= xu <= x[i]:
            h = x[i] - x[i - 1]
            c1 = d2x[i - 1] / 6 / h
            c2 = d2x[i] / 6 / h
            c3 = y[i - 1] / h - d2x[i - 1] * h / 6
            c4 = y[i] / h - d2x[i] * h / 6

            t1 = c1 * (x[i] - xu) ** 3
            t2 = c2 * (xu - x[i - 1]) ** 3
            t3 = c3 * (x[i] - xu)
            t4 = c4 * (xu - x[i - 1])
            yu = t1 + t2 + t3 + t4

            t1 = -3 * c1 * (x[i] - xu) ** 2
            t2 = 3 * c2 * (xu - x[i - 1]) ** 2
            t3 = -c3
            t4 = c4
            dy = t1 + t2 + t3 + t4

            t1 = 6 * c1 * (x[i] - xu)
            t2 = 6 * c2 * (xu - x[i - 1])
            d2y = t1 + t2
            return yu, dy, d2y

    raise ValueError("fora do intervalo")


def spline(x, y, xu):
    n = len(x) - 1
    if n < 2:
        raise ValueError("São necessários pelo menos 3 pontos.")
    e, f, g, r = tridiag(x, y, n)
    decomp(e, f, g, n - 1)
    sol = subst(e, f, g, r, n - 1)
    # d2x[0] = d2x[n] = 0 (spline natural)
    d2x = [0.0] * (n + 1)
    for i in range(1, n):
        d2x[i] = sol[i]
    return interpol(x, y, n, d2x, xu)
