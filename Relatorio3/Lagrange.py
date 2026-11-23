def lagrng(xs, ys, n, x):
    """Interpolação de Lagrange de grau n (n + 1 pontos) avaliada em x."""
    soma = 0
    for i in range(n + 1):
        produto = ys[i]
        for j in range(n + 1):
            if i != j:
                produto = produto * (x - xs[j]) / (xs[i] - xs[j])
        soma = soma + produto
    return soma


# Exemplo: pontos de f(x) = x**2
xs = [1, 2, 4]
ys = [1, 4, 16]
print(lagrng(xs, ys, 2, 3))  # 9.0