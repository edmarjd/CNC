"""
ALGORITMO 5 - Método da Secante (Ruggiero)

Seja a equação f(x) = 0.
"""


def secante(f, x0, x1, eps1=1e-6, eps2=1e-6, max_iter=1000, verbose=False):
    """
    Encontra uma raiz de f(x) = 0 pelo método da secante.

    Parâmetros
    ----------
    f : callable
        Função f(x).
    x0, x1 : float
        Aproximações iniciais.
    eps1 : float
        Precisão para |f(x)|.
    eps2 : float
        Precisão para |x_{k+1} - x_k|.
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

    fx0 = f(x0)
    fx1 = f(x1)

    # Passo 2
    if abs(fx0) < eps1:
        return x0, 0

    # Passo 3
    if abs(fx1) < eps1 or abs(x1 - x0) < eps2:
        return x1, 0

    # Passo 4
    k = 1

    while k <= max_iter:
        # Passo 5
        if fx1 - fx0 == 0:
            raise ZeroDivisionError(
                f"f(x1) - f(x0) = 0 em x0={x0}, x1={x1}. Método falhou."
            )

        x2 = x1 - (fx1 / (fx1 - fx0)) * (x1 - x0)
        fx2 = f(x2)

        if verbose:
            print(f"k={k:3d}  x0={x0:.10f}  x1={x1:.10f}  x2={x2:.10f}  f(x2)={fx2:.3e}")

        # Passo 6
        if abs(fx2) < eps1 or abs(x2 - x1) < eps2:
            return x2, k

        # Passo 7
        x0, fx0 = x1, fx1
        x1, fx1 = x2, fx2

        # Passo 8
        k += 1

    raise RuntimeError(f"Número máximo de iterações ({max_iter}) excedido sem convergência.")


if __name__ == "__main__":
    # Exemplo de uso: raiz de f(x) = x^3 - 9x + 3, entre x0 = 0 e x1 = 0.5
    def f(x):
        return x**3 - 9 * x + 3

    raiz, iteracoes = secante(f, x0=0, x1=0.5, eps1=1e-8, eps2=1e-8, verbose=True)
    print(f"\nRaiz aproximada: x = {raiz:.10f}")
    print(f"f(x) = {f(raiz):.3e}")
    print(f"Número de iterações: {iteracoes}")