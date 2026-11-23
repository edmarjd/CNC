from math import sqrt


def regress(x, y):
    """
    Ajusta a reta y = a0 + a1*x aos pontos (x, y).

    Retorna
    -------
    a1  : inclinação
    a0  : intercepto
    syx : erro padrão da estimativa
    r2  : coeficiente de determinação
    """
    n = len(x)
    if n != len(y):
        raise ValueError("x e y devem ter o mesmo tamanho.")
    if n < 3:
        raise ValueError("São necessários pelo menos 3 pontos (syx divide por n - 2).")

    sumx = sumy = sumxy = sumx2 = 0.0
    st = sr = 0.0

    # Somatórios
    for i in range(n):
        sumx += x[i]
        sumy += y[i]
        sumxy += x[i] * y[i]
        sumx2 += x[i] * x[i]

    xm = sumx / n
    ym = sumy / n

    denominador = n * sumx2 - sumx * sumx
    if denominador == 0:
        raise ValueError("Todos os valores de x são iguais; a reta não é definida.")

    a1 = (n * sumxy - sumx * sumy) / denominador
    a0 = ym - a1 * xm

    # Somas dos quadrados dos resíduos
    for i in range(n):
        st += (y[i] - ym) ** 2
        sr += (y[i] - a1 * x[i] - a0) ** 2

    syx = sqrt(sr / (n - 2))
    r2 = (st - sr) / st if st != 0 else 1.0

    return a1, a0, syx, r2
