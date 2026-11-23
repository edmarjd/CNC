def jacobi(A, b, Toler, IterMax):
    n = len(A)

    # valor inicial de x
    x = [0.0] * n
    v = [0.0] * n
    for i in range(n):
        x[i] = b[i] / A[i][i]

    Iter = 0

    # iterações de Jacobi
    while True:
        Iter = Iter + 1

        for i in range(n):
            Soma = 0
            for j in range(n):
                if i != j:
                    Soma = Soma + A[i][j] * x[j]
            v[i] = (b[i] - Soma) / A[i][i]

        NormaNum = 0
        NormaDen = 0
        for i in range(n):
            t = abs(v[i] - x[i])
            if t > NormaNum:
                NormaNum = t
            if abs(v[i]) > NormaDen:
                NormaDen = abs(v[i])
            x[i] = v[i]

        NormaRel = NormaNum / NormaDen
        print(Iter, x, NormaRel)

        # teste de convergência
        if NormaRel <= Toler or Iter >= IterMax:
            break

    if NormaRel <= Toler:
        Info = 0
    else:
        Info = 1

    return x, Iter, Info