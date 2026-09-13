"""
ALGORITMO 4 - Método de Newton-Raphson (Ruggiero)

Seja a equação f(x) = 0, supondo satisfeitas as hipóteses do Teorema 3
(f, f' e f'' contínuas em um intervalo I contendo a raiz; f'(x) != 0 em I).
"""


def newton_raphson(f, df, x0, eps1=1e-6, eps2=1e-6, max_iter=1000, verbose=False):
    """
    Encontra uma raiz de f(x) = 0 pelo método de Newton-Raphson.

    Parâmetros
    ----------
    f : callable
        Função f(x).
    df : callable
        Derivada f'(x).
    x0 : float
        Aproximação inicial.
    eps1 : float
        Precisão para |f(x)|.
    eps2 : float
        Precisão para |x1 - x0|.
    max_iter : int
        Número máximo de iterações (proteção contra loop infinito).
    verbose : bool
        Se True, imprime o andamento das iterações.

    Retorna
    -------
    x_barra : float
        Aproximação da raiz.
    k : int
        Número de iterações realizadas.
    """

    # Passo 2
    if abs(f(x0)) < eps1:
        return x0, 0

    # Passo 3
    k = 1

    while k <= max_iter:
        # Passo 4
        fx0 = f(x0)
        dfx0 = df(x0)

        if dfx0 == 0:
            raise ZeroDivisionError(f"f'(x0) = 0 em x0 = {x0}. Método falhou.")

        x1 = x0 - fx0 / dfx0

        if verbose:
            print(f"k={k:3d}  x0={x0:.10f}  x1={x1:.10f}  f(x1)={f(x1):.3e}")

        # Passo 5
        if abs(f(x1)) < eps1 or abs(x1 - x0) < eps2:
            return x1, k

        # Passo 6
        x0 = x1

        # Passo 7
        k += 1

    raise RuntimeError(f"Número máximo de iterações ({max_iter}) excedido sem convergência.")


if __name__ == "__main__":
    # Exemplo de uso: raiz de f(x) = x^3 - 9x + 3, próxima de x0 = 0.5
    def f(x):
        return x**3 - 9 * x + 3

    def df(x):
        return 3 * x**2 - 9

    raiz, iteracoes = newton_raphson(f, df, x0=0.5, eps1=1e-8, eps2=1e-8, verbose=True)
    print(f"\nRaiz aproximada: x = {raiz:.10f}")
    print(f"f(x) = {f(raiz):.3e}")
    print(f"Número de iterações: {iteracoes}")