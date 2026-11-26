import math


def euler(f, a, b, y0, m):
    """
    Resolve um PVI  y' = f(x, y),  y(a) = y0  pelo método de Euler.

    Parâmetros de entrada:
        f  : função f(x, y)
        a  : limite inferior
        b  : limite superior
        y0 : valor inicial y(a)
        m  : número de subintervalos

    Parâmetros de saída:
        VetX : abscissas
        VetY : solução do PVI nas abscissas
    """
    h = (b - a) / m
    x = a
    y = y0

    VetX = [x]    # VetX(1) <- x   (em Python o índice começa em 0)
    VetY = [y]    # VetY(1) <- y

    fxy = f(x, y)                 # avaliar f(x, y) em x = x0 e y = y0

    for i in range(1, m + 1):
        x = a + i * h
        y = y + h * fxy
        fxy = f(x, y)             # avaliar f(x, y) em x = xi e y = yi

        VetX.append(x)            # VetX(i+1) <- x
        VetY.append(y)            # VetY(i+1) <- y

    return VetX, VetY


if __name__ == "__main__":
    # Exemplo: y' = x - 2y + 1,  y(0) = 1,  em [0, 1] com m = 10
    # Solução exata: y(x) = 0.5x + 0.25 + 0.75 e^(-2x)
    def f(x, y):
        return x - 2 * y + 1

    def exata(x):
        return 0.5 * x + 0.25 + 0.75 * math.exp(-2 * x)

    VetX, VetY = euler(f, a=0, b=1, y0=1, m=10)

    print(f"{'i':>3} {'x':>8} {'y (Euler)':>14} {'y exata':>14} {'erro':>12}")
    for i, (x, y) in enumerate(zip(VetX, VetY)):
        ye = exata(x)
        print(f"{i:>3} {x:>8.4f} {y:>14.8f} {ye:>14.8f} {abs(y - ye):>12.2e}")