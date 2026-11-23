"""
Trabalho 2 - O Problema dos Três Corpos (planar, gravitacional)
Cálculo Numérico Computacional - 2026/2

Problema
--------
Três massas m1, m2, m3 interagem pela gravitação de Newton:

    r_i'' = sum_{j != i} G m_j (r_j - r_i) / |r_j - r_i|^3 ,   i = 1, 2, 3

Não existe solução analítica geral (Poincaré, 1890). Reescrevemos como um
sistema de 1ª ordem com 12 incógnitas  y = (x1,y1,x2,y2,x3,y3, vx1,...,vy3)
e integramos numericamente de DUAS formas:

  Forma 1: Método de Euler explícito         (ordem 1)
  Forma 2: Método de Runge-Kutta de 4ª ordem (ordem 4)

Caso de teste: órbita em "oito" (Chenciner & Montgomery, 2000), com G = m = 1,
período T ≈ 6.32591398 -> após um período os corpos voltam à posição inicial.
Verificação: conservação da energia e ordem de convergência.
Limitação: no problema Pitagórico (Burrau) há encontros muito próximos e o
passo fixo deixa de conservar a energia.
"""
import numpy as np

G = 1.0

# Órbita em oito (Chenciner & Montgomery / Simó)
P1 = np.array([0.97000436, -0.24308753])
V3 = np.array([-0.93240737, -0.86473146])
OITO_Y0 = np.concatenate([P1, -P1, [0.0, 0.0],             # posições  (corpo 3 no centro)
                          -V3 / 2, -V3 / 2, V3])           # velocidades
OITO_M = np.array([1.0, 1.0, 1.0])
OITO_T = 6.32591398

# Problema Pitagórico (Burrau, 1913): massas 3,4,5 nos vértices de um
# triângulo retângulo 3-4-5, partindo do repouso
PIT_Y0 = np.array([1.0, 3.0, -2.0, -1.0, 1.0, -1.0, 0, 0, 0, 0, 0, 0], float)
PIT_M = np.array([3.0, 4.0, 5.0])


def f(t, y, m):
    """Lado direito do sistema y' = f(t, y)."""
    r = y[:6].reshape(3, 2)
    a = np.zeros((3, 2))
    for i in range(3):
        for j in range(3):
            if i != j:
                d = r[j] - r[i]
                a[i] += G * m[j] * d / np.dot(d, d) ** 1.5
    return np.concatenate([y[6:], a.ravel()])


def euler(fun, y0, t0, tf, h, m):
    n = int(round((tf - t0) / h))
    t = t0 + h * np.arange(n + 1)
    Y = np.empty((n + 1, len(y0)))
    Y[0] = y0
    for k in range(n):
        Y[k + 1] = Y[k] + h * fun(t[k], Y[k], m)
    return t, Y


def rk4(fun, y0, t0, tf, h, m):
    n = int(round((tf - t0) / h))
    t = t0 + h * np.arange(n + 1)
    Y = np.empty((n + 1, len(y0)))
    Y[0] = y0
    for k in range(n):
        tk, yk = t[k], Y[k]
        k1 = fun(tk, yk, m)
        k2 = fun(tk + h / 2, yk + h / 2 * k1, m)
        k3 = fun(tk + h / 2, yk + h / 2 * k2, m)
        k4 = fun(tk + h, yk + h * k3, m)
        Y[k + 1] = yk + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return t, Y


def energia(Y, m):
    """Energia total E = cinética + potencial (deve ser constante)."""
    Y = np.atleast_2d(Y)
    r = Y[:, :6].reshape(-1, 3, 2)
    v = Y[:, 6:].reshape(-1, 3, 2)
    K = 0.5 * np.sum(m[None, :] * np.sum(v**2, axis=2), axis=1)
    U = np.zeros(len(Y))
    for i in range(3):
        for j in range(i + 1, 3):
            U -= G * m[i] * m[j] / np.linalg.norm(r[:, i] - r[:, j], axis=1)
    return K + U


def resolver(verbose=True):
    res = {}
    E0 = energia(OITO_Y0, OITO_M)[0]
    res["E0"] = E0

    # 1) Comparação direta com o mesmo passo h (~0.0105), 3 períodos
    h = OITO_T / 600
    tf = 3 * OITO_T
    for nome, met in [("euler", euler), ("rk4", rk4)]:
        t, Y = met(f, OITO_Y0, 0.0, tf, h, OITO_M)
        res[nome] = (t, Y)
        res[nome + "_dE"] = np.abs((energia(Y, OITO_M) - E0) / E0)

    # 2) Ordem de convergência: erro em t = T (estado volta ao inicial)
    #    comparado a uma solução de referência RK4 com passo muito pequeno
    _, Yref = rk4(f, OITO_Y0, 0.0, OITO_T, OITO_T / 20000, OITO_M)
    yref = Yref[-1]
    conv_e, conv_r = [], []
    for n in [3200, 6400, 12800, 25600, 51200, 102400]:       # Euler precisa de h pequeno
        _, Ye = euler(f, OITO_Y0, 0.0, OITO_T, OITO_T / n, OITO_M)
        conv_e.append((OITO_T / n, np.linalg.norm(Ye[-1] - yref)))
    for n in [200, 400, 800, 1600, 3200]:
        _, Yr = rk4(f, OITO_Y0, 0.0, OITO_T, OITO_T / n, OITO_M)
        conv_r.append((OITO_T / n, np.linalg.norm(Yr[-1] - yref)))
    res["conv_e"], res["conv_r"] = np.array(conv_e), np.array(conv_r)
    res["ordens"] = (np.polyfit(np.log(res["conv_e"][:, 0]), np.log(res["conv_e"][:, 1]), 1)[0],
                     np.polyfit(np.log(res["conv_r"][:, 0]), np.log(res["conv_r"][:, 1]), 1)[0])
    res["ret_err"] = np.linalg.norm(yref - OITO_Y0)          # fechamento da órbita

    # 3) Limitação: problema Pitagórico (encontro próximo em t ~ 1.88)
    pit = {}
    for hp in (1e-2, 1e-3, 2e-4):
        tp, Yp = rk4(f, PIT_Y0, 0.0, 3.0, hp, PIT_M)
        Ep = energia(Yp, PIT_M)
        pit[hp] = (tp, Yp, np.abs((Ep - Ep[0]) / Ep[0]))
    res["pit"] = pit

    if verbose:
        print(f"Energia inicial (oito): E0 = {E0:.8f}")
        for nome in ("euler", "rk4"):
            t, Y = res[nome]
            k = int(round(OITO_T / h))
            print(f"{nome:6s} h={h}: |y(T)-y(0)| = {np.linalg.norm(Y[k]-OITO_Y0):.3e}"
                  f"   max |ΔE/E0| (3T) = {res[nome+'_dE'].max():.3e}")
        print(f"Fechamento da órbita de referência |y(T)-y(0)| = {res['ret_err']:.2e}")
        print("\nConvergência em t = T (Euler):   h       erro")
        for hh, ee in res["conv_e"]:
            print(f"  {hh:.2e}  {ee:.3e}")
        print("Convergência em t = T (RK4):     h       erro")
        for hh, er in res["conv_r"]:
            print(f"  {hh:.2e}  {er:.3e}")
        print("  ordem observada: Euler ≈ %.2f   RK4 ≈ %.2f" % res["ordens"])
        for hp, (tp, Yp, dE) in res["pit"].items():
            print(f"Pitagórico RK4 h={hp:g}: max |ΔE/E0| até t=3: {dE.max():.2e}")
    return res


if __name__ == "__main__":
    resolver()
