"""Gera tres_corpos.ipynb (autocontido, para o Google Colab) a partir de tres_corpos.py."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def md(text):
    return {"cell_type": "markdown", "metadata": {}, "source": text.strip("\n").splitlines(True)}


def code(text):
    return {"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [],
            "source": text.strip("\n").splitlines(True)}


def main():
    src = open(os.path.join(HERE, "tres_corpos.py"), encoding="utf-8").read()
    src = src.replace('if __name__ == "__main__":\n    resolver()\n', "")
    cells = [
        md(r"""
# Trabalho 2 — O Problema dos Três Corpos
**Cálculo Numérico Computacional — UFPel**
**Nome:** Edmar Jacinto Domingos Francisco

$$m_i\,\ddot{\mathbf r}_i = \sum_{j\ne i} G\,m_i m_j\,\frac{\mathbf r_j-\mathbf r_i}{|\mathbf r_j-\mathbf r_i|^3}$$

Reescrito como PVI de 12 EDOs de 1ª ordem e resolvido pelo **método de Runge-Kutta de 4ª ordem (RK4)**:
* **RK4 com passo fixo** — órbita em oito (Chenciner & Montgomery, 2000);
* **RK4 com passo adaptativo** (duplicação de passo + Richardson) — problema Pitagórico (Burrau, 1913),
  onde o passo fixo falha nos encontros próximos. O adaptativo controla o erro *local*, mas não resolve
  o problema: o sistema é caótico e a trajetória depende da tolerância.

Validação: conservação de energia, momento angular e momento linear; periodicidade; ordem de convergência (≈ 4).
"""),
        md("## Implementação"),
        code(src),
        md("## Solução (leva alguns segundos)"),
        code("res = resolver()"),
        md("## Órbita em oito e grandezas conservadas"),
        code("""
import matplotlib.pyplot as plt
t, Y = res["rk4"]
fig, ax = plt.subplots(1, 2, figsize=(14, 4))
for i in range(3):
    ax[0].plot(Y[:, 2*i], Y[:, 2*i+1], lw=2.4 - 0.9*i, label=f"corpo {i+1}")
ax[0].set_aspect("equal"); ax[0].set_title("RK4, h = T/600, 3 períodos"); ax[0].legend()
ax[1].semilogy(t, res["dE"] + 1e-18, label="|ΔE/E0|")
ax[1].semilogy(t, res["dL"] + 1e-18, label="|ΔL|")
ax[1].semilogy(t, res["P"] + 1e-18, label="|P|")
ax[1].set_xlabel("t"); ax[1].legend()
plt.show()
"""),
        md("## Ordem de convergência (razões → 16)"),
        code("""
conv = res["conv"]
plt.loglog(conv[:, 0], conv[:, 1], "s-", label="erro em t = T (ordem %.2f)" % res["ordem"])
plt.loglog(conv[:, 0], conv[:, 2], "o-", label="max |ΔE/E0| (ordem %.2f)" % res["ordem_E"])
plt.xlabel("h"); plt.legend(); plt.show()
print("razões e(h)/e(h/2):", res["razoes"].round(2))
"""),
        md("## Longo prazo: deriva da energia (RK4 não é simplético)"),
        code("""
tl, dEl = res["longo"]
plt.plot(tl / OITO_T, dEl); plt.xlabel("t / T"); plt.ylabel("|ΔE/E0|"); plt.show()
"""),
        md("## Problema Pitagórico: passo fixo × adaptativo"),
        code("""
ta, Ya, dEa, Ha, nav = res["pit_ad"]
fig, ax = plt.subplots(1, 3, figsize=(16, 4))
for hp, (tp, _, dE, _) in res["pit"].items():
    ax[0].semilogy(tp, dE + 1e-17, label=f"fixo h = {hp:g}")
k = ta <= 10
ax[0].semilogy(ta[k], dEa[k] + 1e-17, label="adaptativo"); ax[0].legend(); ax[0].set_title("|ΔE/E0|")
ax[1].semilogy(ta[1:], Ha); ax[1].set_title("passo aceito h(t)")
for i, m in enumerate(PIT_M):
    ax[2].plot(Ya[:, 2*i], Ya[:, 2*i+1], lw=0.6, label=f"m = {m:.0f}")
ax[2].set_aspect("equal"); ax[2].legend(); ax[2].set_title("0 ≤ t ≤ 70: m = 3 é ejetado")
plt.show()
"""),
        md("## O passo adaptativo não resolve tudo: sensibilidade à tolerância (caos)"),
        code("""
tg = res["sens_t"]
fig, ax = plt.subplots(1, 2, figsize=(14, 4))
for tol in (1e-8, 1e-10):
    ax[0].semilogy(tg[1:], res["sens"][tol]["dif"][1:] + 1e-16, label=f"tol = {tol:g}")
ax[0].set_title("diferença de posições contra tol = 1e-12"); ax[0].set_xlabel("t"); ax[0].legend()
for tol in (1e-8, 1e-10, 1e-12):
    s = res["sens"][tol]
    ax[1].plot(s["Y"][:, 0], s["Y"][:, 1], lw=0.8, label=f"tol = {tol:g}  (max|ΔE/E0| = {s['dE']:.1e})")
ax[1].set_title("trajetória do corpo m = 3"); ax[1].legend()
plt.show()
"""),
        md("### Animação (opcional)"),
        code("""
from matplotlib import animation
from IPython.display import HTML
t, Y = res["rk4"]
fig, ax = plt.subplots(figsize=(6, 3.5)); ax.set_xlim(-1.3, 1.3); ax.set_ylim(-0.6, 0.6); ax.set_aspect("equal")
pts = [ax.plot([], [], "o", ms=10)[0] for _ in range(3)]
rastro = [ax.plot([], [], lw=1)[0] for _ in range(3)]
def quadro(k):
    k *= 5
    for i in range(3):
        pts[i].set_data([Y[k, 2*i]], [Y[k, 2*i+1]])
        rastro[i].set_data(Y[max(0, k-150):k, 2*i], Y[max(0, k-150):k, 2*i+1])
    return pts + rastro
anim = animation.FuncAnimation(fig, quadro, frames=len(Y)//5, interval=20, blit=True)
plt.close(fig); HTML(anim.to_jshtml())
"""),
    ]
    nb = {"cells": cells, "nbformat": 4, "nbformat_minor": 5,
          "metadata": {"kernelspec": {"name": "python3", "display_name": "Python 3"},
                       "language_info": {"name": "python"}}}
    path = os.path.join(HERE, "tres_corpos.ipynb")
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(nb, fh, ensure_ascii=False, indent=1)
    print("gerado:", path)


if __name__ == "__main__":
    main()
