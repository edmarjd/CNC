def newt_int(x, y, n, xi):
    """
    Interpolação de Newton (diferenças divididas) avaliada em xi.
 
    """
    # Tabela de diferenças divididas
    fdd = [[0.0] * (n + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        fdd[i][0] = y[i]

    for j in range(1, n + 1):
        for i in range(n - j + 1):
            fdd[i][j] = (fdd[i + 1][j - 1] - fdd[i][j - 1]) / (x[i + j] - x[i])

    # Interpolação
    xterm = 1.0
    yint = [0.0] * (n + 1)
    ea = [0.0] * n
    yint[0] = fdd[0][0]

    for order in range(1, n + 1):
        xterm = xterm * (xi - x[order - 1])
        yint2 = yint[order - 1] + fdd[0][order] * xterm
        ea[order - 1] = yint2 - yint[order - 1]
        yint[order] = yint2

    return yint, ea


# Exemplo: pontos de f(x) = x**2
x = [1, 2, 4]
y = [1, 4, 16]
yint, ea = newt_int(x, y, 2, 3)
print(yint)  # [1.0, 7.0, 9.0]
print(ea)    # [6.0, 2.0]