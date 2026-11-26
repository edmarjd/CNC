import math


def rk4(f, a, b, y0, m):
    """
    Resolve um PVI  y' = f(x, y),  y(a) = y0  pelo método de Runge-Kutta de ordem 4.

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
    xt = a
    yt = y0

    VetX = [xt]   # VetX(1) <- xt   (em Python o índice começa em 0)
    VetY = [yt]   # VetY(1) <- yt

    for i in range(1, m + 1):
        x = xt
        y = yt
        k1 = f(x, y)                     # avaliar f(x, y)

        x = xt + h / 2
        y = yt + h / 2 * k1
        k2 = f(x, y)                     # avaliar f(x, y)

        y = yt + h / 2 * k2              # x continua em xt + h/2
        k3 = f(x, y)                     # avaliar f(x, y)

        x = xt + h
        y = yt + h * k3
        k4 = f(x, y)                     # avaliar f(x, y)

        xt = a + i * h
        yt = yt + h / 6 * (k1 + 2 * (k2 + k3) + k4)

        VetX.append(xt)                  # VetX(i+1) <- xt
        VetY.append(yt)                  # VetY(i+1) <- yt

    return VetX, VetY


if __name__ == "__main__":
    # Exemplo: y' = x - 2y + 1,  y(0) = 1,  em [0, 1] com m = 10
    # Solução exata: y(x) = 0.5x + 0.25 + 0.75 e^(-2x)
    def f(x, y):
        return x - 2 * y + 1

    def exata(x):
        return 0.5 * x + 0.25 + 0.75 * math.exp(-2 * x)

    VetX, VetY = rk4(f, a=0, b=1, y0=1, m=10)

    print(f"{'i':>3} {'x':>8} {'y (RK4)':>14} {'y exata':>14} {'erro':>12}")
    for i, (x, y) in enumerate(zip(VetX, VetY)):
        ye = exata(x)
        print(f"{i:>3} {x:>8.4f} {y:>14.8f} {ye:>14.8f} {abs(y - ye):>12.2e}")