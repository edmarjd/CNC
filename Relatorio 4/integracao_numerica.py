# Regra dos trapézios

def trap(h, f0, f1):
   
    return h * (f0 + f1) / 2


def trapm(h, n, f):

    soma = f[0]
    for i in range(1, n):     
        soma += 2 * f[i]
    soma += f[n]
    return h * soma / 2


# Regras de Simpson

def simp13(h, f0, f1, f2):
    """(a) Aplicação única da regra 1/3 de Simpson."""
    return 2 * h * (f0 + 4 * f1 + f2) / 6


def simp38(h, f0, f1, f2, f3):
    """(b) Aplicação única da regra 3/8 de Simpson."""
    return 3 * h * (f0 + 3 * (f1 + f2) + f3) / 8


def simp13m(h, n, f):
    """(c) Aplicação múltipla da regra 1/3 de Simpson (n deve ser par)."""
    soma = f[0]
    for i in range(1, n - 1, 2):   # i = 1, 3, ..., n-3
        soma += 4 * f[i] + 2 * f[i + 1]
    soma += 4 * f[n - 1] + f[n]
    return h * soma / 3


def simpint(a, b, n, f):
    """(d) Simpson para número par ou ímpar de segmentos (n >= 1)."""
    h = (b - a) / n
    if n == 1:
        soma = trap(h, f[n - 1], f[n])
    else:
        soma = 0.0
        m = n
        impar = n / 2 - int(n / 2)
        if impar > 0 and n > 1:
            # usa a regra 3/8 nos três últimos segmentos
            soma += simp38(h, f[n - 3], f[n - 2], f[n - 1], f[n])
            m = n - 3
        if m > 1:
            # usa a regra 1/3 múltipla nos m primeiros segmentos
            soma += simp13m(h, m, f)
    return soma



if __name__ == "__main__":
    def func(x):
        return 0.2 + 25*x - 200*x**2 + 675*x**3 - 900*x**4 + 400*x**5

    a, b = 0.0, 0.8
    exato = 1.640533

    def pontos(n):
        h = (b - a) / n
        return h, [func(a + i * h) for i in range(n + 1)]

    def mostra(nome, valor):
        erro = abs(exato - valor) / exato * 100
        print(f"{nome:<28s} I = {valor:.6f}   Et = {erro:7.3f} %")

    print(f"Valor exato: {exato}\n")

    h, f = pontos(1)
    mostra("Trap (1 segmento)", trap(h, f[0], f[1]))

    for n in (2, 4, 10):
        h, f = pontos(n)
        mostra(f"Trapm (n = {n})", trapm(h, n, f))

    h, f = pontos(2)
    mostra("Simp13 (n = 2)", simp13(h, f[0], f[1], f[2]))

    h, f = pontos(3)
    mostra("Simp38 (n = 3)", simp38(h, f[0], f[1], f[2], f[3]))

    for n in (4, 10):
        h, f = pontos(n)
        mostra(f"Simp13m (n = {n})", simp13m(h, n, f))

    for n in (1, 2, 3, 4, 5, 6, 7):
        _, f = pontos(n)
        mostra(f"SimpInt (n = {n})", simpint(a, b, n, f))
