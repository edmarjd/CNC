import math

def cholesky(A):
    # cópia profunda para não sobrescrever a matriz original
    A = [linha[:] for linha in A]
    n = len(A)

    Det = 1
    Info = 0

    for j in range(n):
        Soma = 0
        for k in range(j):                  # k = 0 .. j-1
            Soma = Soma + A[j][k] * A[j][k]
        t = A[j][j] - Soma

        if t > 0:
            A[j][j] = math.sqrt(t)
            r = 1 / A[j][j]
            Det = Det * t
        else:
            Info = j + 1                    # +1 para seguir a numeração 1..n do pseudocódigo
            print("matriz não é definida positiva")
            return A, Det, Info             # abandone

        for i in range(j + 1, n):           # i = j+1 .. n-1
            Soma = 0
            for k in range(j):
                Soma = Soma + A[i][k] * A[j][k]
            A[i][j] = (A[i][j] - Soma) * r

    return A, Det, Info
