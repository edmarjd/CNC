def falsa_Posicao(f, a, b, eps1, eps2):

    # Passo 2: testes iniciais
    if (b - a) < eps1:
        return (a + b) / 2, 0
    if abs(f(a)) < eps2:
        return a, 0
    if abs(f(b)) < eps2:
        return b, 0

    # Passo 3 e 4
    k = 1
    M = f(a)

    while True:

        # Passo 5: fórmula da falsa posição
        x = (a * f(b) - b * f(a)) / (f(b) - f(a))

        # Passo 6
        if abs(f(x)) < eps2:
            return x, k

        # Passos 7 e 8
        if M * f(x) > 0:
            a = x
        else:
            b = x

        # Passo 9
        if (b - a) < eps1:
            return (a + b) / 2, k

        # Passo 10
        k += 1


if __name__ == "__main__":
    def f(x):
        return x**3 - 9*x + 5

    a, b = 0.5, 2
    eps1 = 0.01
    eps2 = 0.001

    raiz, iteracoes = falsa_Posicao(f, a, b, eps1, eps2)

    print(f"Raiz aproximada: {raiz}")
    print(f"Número de iterações: {iteracoes}")
    print(f"f(raiz) = {f(raiz)}")