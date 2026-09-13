
def bissecao(f, a, b, eps):

    if (b - a) < eps:
        x = (a + b) / 2
        return x, 0

    k = 1

    M = f(a)

    while True:

        x = (a + b) / 2

    
        if M * f(x) > 0:
            a = x
        else:
           
            b = x

        if (b - a) < eps:
            x = (a + b) / 2
            return x, k

        k += 1


if __name__ == "__main__":
    def f(x):
        return x**3 - 9*x + 5

    a, b = 0.5 , 2
    epsilon = 0.01

    raiz, iteracoes = bissecao(f, a, b, epsilon)

    print(f"Raiz aproximada: {raiz}")
    print(f"Número de iterações: {iteracoes}")
    print(f"f(raiz) = {f(raiz)}")