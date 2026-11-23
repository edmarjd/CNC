import math

import matplotlib.pyplot as plt
import numpy as np


def regressao_potencia(x, y):

    if len(x) != len(y):
        raise ValueError("x e y precisam ter o mesmo tamanho")
    if any(v <= 0 for v in x) or any(v <= 0 for v in y):
        raise ValueError("x e y precisam ser > 0 para aplicar o logaritmo")

    n = len(x)
    X = [math.log(v) for v in x]   # ln(x)
    Y = [math.log(v) for v in y]   # ln(y)

    sx = sum(X)
    sy = sum(Y)
    sxy = sum(xi * yi for xi, yi in zip(X, Y))
    sxx = sum(xi ** 2 for xi in X)

    # coeficiente angular (a) e linear (B = ln b)
    a = (n * sxy - sx * sy) / (n * sxx - sx ** 2)
    B = (sx * sxy - sy * sxx) / (sx ** 2 - n * sxx)
    b = math.exp(B)

    return a, b, B


def r_quadrado(y, y_pred):
    y = np.asarray(y, dtype=float)
    y_pred = np.asarray(y_pred, dtype=float)
    ss_res = np.sum((y - y_pred) ** 2)
    ss_tot = np.sum((y - y.mean()) ** 2)
    return 1 - ss_res / ss_tot
