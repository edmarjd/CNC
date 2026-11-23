"""Gera as figuras da apresentação do Trabalho 2 (três corpos)."""
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "_assets"))
import beamer_ufpel  # noqa: F401  (configura fonte/cores do matplotlib)
import matplotlib.pyplot as plt
import tres_corpos as tc

OUT = os.path.join(HERE, "figuras")
os.makedirs(OUT, exist_ok=True)
AZ, LAR, VERM, VERDE = "#00418C", "#F5A500", "#C0392B", "#2E8B57"
CORES = [AZ, LAR, VERM]
plt.rcParams.update({"font.size": 8, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.titlesize": 8.5, "legend.frameon": False, "legend.fontsize": 7})


def save(fig, nome):
    fig.tight_layout(pad=0.3)
    fig.savefig(os.path.join(OUT, nome), dpi=300, transparent=True)
    plt.close(fig)


def orbitas(ax, Y, titulo, lim=None, final=True):
    for i, lw in zip(range(3), (2.4, 1.4, 0.6)):
        ax.plot(Y[:, 2 * i], Y[:, 2 * i + 1], color=CORES[i], lw=lw, label=f"corpo {i+1}")
        if final:
            ax.plot(Y[-1, 2 * i], Y[-1, 2 * i + 1], "o", color=CORES[i], mec="k", mew=0.4, ms=4)
    ax.set_aspect("equal", "datalim")
    ax.set_title(titulo)
    if lim:
        ax.set_xlim(*lim[0]); ax.set_ylim(*lim[1])


def gerar(res=None):
    res = res or tc.resolver(verbose=False)

    # 0) Condição inicial da órbita em oito
    _, Yr = tc.rk4(tc.f, tc.OITO_Y0, 0.0, tc.OITO_T, tc.OITO_T / 2000, tc.OITO_M)
    fig, ax = plt.subplots(figsize=(2.9, 1.75))
    ax.plot(Yr[:, 0], Yr[:, 1], color="0.75", lw=1.2, zorder=0)
    y0 = tc.OITO_Y0
    for i in range(3):
        x, y, vx, vy = y0[2 * i], y0[2 * i + 1], y0[6 + 2 * i], y0[7 + 2 * i]
        ax.plot(x, y, "o", color=CORES[i], mec="k", mew=0.5, ms=7, zorder=3)
        ax.annotate("", (x + 0.35 * vx, y + 0.35 * vy), (x, y),
                    arrowprops=dict(arrowstyle="-|>", color=CORES[i], lw=1.2), zorder=2)
        ax.text(x, y - 0.17, f"$m_{i+1}$", ha="center", va="top", fontsize=8)
    ax.set_aspect("equal"); ax.axis("off")
    save(fig, "ci_oito.png")

    # 1) Trajetórias Euler x RK4 (mesmo h, 3 períodos)
    t, Ye = res["euler"]
    _, Yk = res["rk4"]
    fig, axs = plt.subplots(1, 2, figsize=(5.6, 2.2))
    orbitas(axs[0], Ye, "Euler explícito", lim=((-2.2, 2.2), (-1.2, 1.2)))
    orbitas(axs[1], Yk, "Runge-Kutta 4", lim=((-1.3, 1.3), (-0.6, 0.6)))
    axs[1].legend(loc="upper center", ncol=3, bbox_to_anchor=(0.5, 1.02), fontsize=6.5)
    axs[1].set_title("Runge-Kutta 4", pad=14)
    save(fig, "trajetorias.png")

    # 2) Energia
    fig, ax = plt.subplots(figsize=(3.4, 2.2))
    ax.semilogy(t, res["euler_dE"] + 1e-17, color=LAR, lw=1.3, label="Euler")
    ax.semilogy(t, res["rk4_dE"] + 1e-17, color=AZ, lw=1.3, label="RK4")
    for k in range(1, 4):
        ax.axvline(k * tc.OITO_T, color="0.8", lw=0.6, ls=":")
    ax.set_ylim(1e-14, 2)
    ax.set_xlabel("t"); ax.set_ylabel(r"$|E(t) - E_0| \, / \, |E_0|$")
    ax.legend(loc="center right")
    save(fig, "energia.png")

    # 3) Convergência
    ce, cr = res["conv_e"], res["conv_r"]
    pe, pr = res["ordens"]
    fig, ax = plt.subplots(figsize=(3.4, 2.3))
    ax.loglog(ce[:, 0], ce[:, 1], "o-", color=LAR, ms=4, label=f"Euler (inclinação {pe:.2f})".replace(".", ","))
    ax.loglog(cr[:, 0], cr[:, 1], "s-", color=AZ, ms=4, label=f"RK4 (inclinação {pr:.2f})".replace(".", ","))
    hh = np.logspace(-4.3, -1.4, 10)
    ax.loglog(hh, ce[2, 1] * (hh / ce[2, 0]) ** 1, ":", color="0.55", lw=1)
    ax.loglog(hh, cr[2, 1] * (hh / cr[2, 0]) ** 4, ":", color="0.55", lw=1)
    ax.set_ylim(1e-12, 30)
    ax.set_xlabel("passo h"); ax.set_ylabel(r"$\|y_h(T) - y_{ref}(T)\|$")
    ax.legend(loc="lower left")
    save(fig, "convergencia.png")

    # 4) Pitagórico
    pit = res["pit"]
    fig, axs = plt.subplots(1, 2, figsize=(5.6, 2.15), gridspec_kw={"width_ratios": [1, 1.25]})
    tp, Yp, _ = pit[2e-4]
    k = int(np.searchsorted(tp, 1.95))
    orbitas(axs[0], Yp[:k], r"RK4, $h = 2\cdot 10^{-4}$, $0 \leq t \leq 1{,}95$")
    for i in range(3):
        axs[0].plot(tc.PIT_Y0[2 * i], tc.PIT_Y0[2 * i + 1], "s", color=CORES[i], ms=4)
        axs[0].text(tc.PIT_Y0[2 * i] + 0.15, tc.PIT_Y0[2 * i + 1], f"m={tc.PIT_M[i]:.0f}", fontsize=7)
    axs[0].set_xlim(-2.5, 2.5); axs[0].set_ylim(-1.6, 3.4)
    ax = axs[1]
    for hp, cor in zip((1e-2, 1e-3, 2e-4), (LAR, VERM, AZ)):
        tp, _, dE = pit[hp]
        ax.semilogy(tp, dE + 1e-17, color=cor, lw=1.1, label=f"h = {hp:g}".replace(".", ","))
    ax.axvline(1.879, color="0.6", ls=":", lw=0.8)
    ax.text(1.93, 1e-12, "encontro\npróximo", fontsize=7, color="0.35")
    ax.set_ylim(1e-16, 1e4)
    ax.set_xlabel("t"); ax.set_ylabel(r"$|\Delta E / E_0|$")
    ax.legend(loc="upper left")
    save(fig, "pitagorico.png")
    return res


if __name__ == "__main__":
    gerar()
    print("figuras salvas em", OUT)
