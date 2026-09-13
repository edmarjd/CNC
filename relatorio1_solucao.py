"""
Relatório 1 - Resolução Numérica de Equações Algébricas e Transcendentes
Cálculo Numérico Computacional - Profa. Larissa A. de Freitas

Este script resolve os 4 problemas propostos:
  1) Paraquedista            -> Método da Bissecção
  2) Canal de Manning        -> Método da Falsa Posição
  3) Van der Waals (gás real)-> Método de Newton-Raphson
  4) Circuito com diodo      -> Método da Secante

Ao executar, o script imprime as explicações, as tabelas de iteração
de cada método e salva os gráficos pedidos como arquivos .png na mesma
pasta do script.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")  # gera os PNGs sem precisar de tela
import matplotlib.pyplot as plt
import pandas as pd

pd.set_option("display.float_format", lambda x: f"{x:,.6f}")


# ======================================================================
# MÉTODOS NUMÉRICOS (genéricos, reutilizados nos 4 problemas)
# ======================================================================

def bisseccao(f, xl, xu, tol=0.5, max_iter=50):
    """Método da Bissecção. Retorna lista de linhas [i, xl, xu, xr, f(xr), ea]."""
    rows = []
    xr_old = None
    for i in range(1, max_iter + 1):
        xr = (xl + xu) / 2
        fxr = f(xr)
        ea = None if xr_old is None else abs((xr - xr_old) / xr) * 100
        rows.append([i, xl, xu, xr, fxr, ea])
        if f(xl) * fxr < 0:
            xu = xr
        else:
            xl = xr
        if ea is not None and ea < tol:
            break
        xr_old = xr
    return rows


def falsa_posicao(f, xl, xu, tol=0.1, max_iter=50):
    """Método da Falsa Posição. Retorna lista [i, xl, xu, xr, f(xr), ea]."""
    rows = []
    xr_old = None
    for i in range(1, max_iter + 1):
        fxl, fxu = f(xl), f(xu)
        xr = xu - fxu * (xl - xu) / (fxl - fxu)
        fxr = f(xr)
        ea = None if xr_old is None else abs((xr - xr_old) / xr) * 100
        rows.append([i, xl, xu, xr, fxr, ea])
        if fxl * fxr < 0:
            xu = xr
        else:
            xl = xr
        if ea is not None and ea < tol:
            break
        xr_old = xr
    return rows


def newton_raphson(f, df, x0, tol=1e-4, max_iter=50):
    """Método de Newton-Raphson. Retorna lista [i, xi, f(xi), f'(xi), xi+1, ea]."""
    rows = []
    xi = x0
    for i in range(1, max_iter + 1):
        fxi = f(xi)
        dfxi = df(xi)
        xi1 = xi - fxi / dfxi
        ea = abs((xi1 - xi) / xi1) * 100
        rows.append([i, xi, fxi, dfxi, xi1, ea])
        if ea < tol:
            break
        xi = xi1
    return rows


def secante(f, x0, x1, tol=1e-4, max_iter=50):
    """Método da Secante. Retorna lista [i, x0, x1, f(x0), f(x1), x2, ea]."""
    rows = []
    fx0, fx1 = f(x0), f(x1)
    for i in range(1, max_iter + 1):
        x2 = x1 - fx1 * (x1 - x0) / (fx1 - fx0)
        ea = abs((x2 - x1) / x2) * 100
        rows.append([i, x0, x1, fx0, fx1, x2, ea])
        if ea < tol:
            break
        x0, fx0 = x1, fx1
        x1, fx1 = x2, f(x2)
    return rows


def imprime_titulo(texto):
    print("\n" + "=" * 78)
    print(texto)
    print("=" * 78)


# ======================================================================
# PROBLEMA 1 - Paraquedista (Bissecção)
# ======================================================================

def problema1():
    imprime_titulo("PROBLEMA 1 - Paraquedista em queda livre (Método da Bissecção)")

    g, m, t, v_medido = 9.81, 68.1, 10.0, 40.0

    def f1(c):
        return (g * m / c) * (1 - np.exp(-c * t / m)) - v_medido

    print("Modelo:  v(t) = (g*m/c) * (1 - exp(-c*t/m))")
    print("Equação f(c) = (g*m/c)*(1 - exp(-c*t/m)) - v = 0\n")

    # b) gráfico
    c_vals = np.linspace(5, 25, 400)
    plt.figure(figsize=(8, 5))
    plt.axhline(0, color="black", linewidth=0.8)
    plt.plot(c_vals, f1(c_vals), color="tab:blue", linewidth=2)
    plt.xlabel("c (kg/s)")
    plt.ylabel("f(c)")
    plt.title("Problema 1 - f(c) x c (Paraquedista)")
    plt.grid(alpha=0.3)
    plt.savefig("problema1_grafico.png", dpi=150, bbox_inches="tight")
    plt.close()
    print("Gráfico salvo em: problema1_grafico.png")

    # c) verificação da troca de sinal
    fc10, fc20 = f1(10), f1(20)
    print(f"\nf(10) = {fc10:.6f}")
    print(f"f(20) = {fc20:.6f}")
    print(f"f(10)*f(20) = {fc10*fc20:.6f}  -> "
          f"{'há troca de sinal, raiz garantida em (10,20) pelo TVI' if fc10*fc20 < 0 else 'NÃO há troca de sinal'}")
    print("\nA troca de sinal é importante pois, pelo Teorema do Valor Intermediário,")
    print("garante a existência de ao menos uma raiz no intervalo — e é essa garantia")
    print("que sustenta a lógica de bracketing usada pela Bissecção a cada iteração.")

    # d) bissecção
    rows = bisseccao(f1, 10, 20, tol=0.5)
    df = pd.DataFrame(rows, columns=["i", "cl", "cu", "cr", "f(cr)", "ea (%)"])
    print("\nTabela de iterações (Bissecção):")
    print(df.to_string(index=False))

    c_raiz = rows[-1][3]
    print(f"\n>> Raiz aproximada: c = {c_raiz:.4f} kg/s  ({len(rows)} iterações)")

    # e) interpretação física
    print("\nInterpretação física: um valor maior de c representa maior resistência do")
    print("ar (arrasto). Isso reduz a velocidade terminal (v_term = g*m/c) e faz o")
    print("paraquedista atingir essa velocidade limite mais rapidamente.")

    return c_raiz


# ======================================================================
# PROBLEMA 2 - Canal de Manning (Falsa Posição)
# ======================================================================

def problema2():
    imprime_titulo("PROBLEMA 2 - Canal retangular (Método da Falsa Posição)")

    b, n, S, Q = 3.0, 0.025, 0.001, 5.0

    def f2(y):
        A = b * y
        Rh = (b * y) / (b + 2 * y)
        return (1 / n) * A * Rh ** (2 / 3) * S ** 0.5 - Q

    print("Modelo (Manning): Q = (1/n) * A * Rh^(2/3) * S^(1/2),  A=b*y,  Rh=b*y/(b+2y)")
    print("Equação f(y) = (1/n)*(b*y)*(b*y/(b+2y))^(2/3)*S^0.5 - Q = 0\n")

    # b) gráfico
    y_vals = np.linspace(0.2, 3.0, 400)
    plt.figure(figsize=(8, 5))
    plt.axhline(0, color="black", linewidth=0.8)
    plt.plot(y_vals, f2(y_vals), color="tab:green", linewidth=2)
    plt.xlabel("y (m)")
    plt.ylabel("f(y)")
    plt.title("Problema 2 - f(y) x y (Canal de Manning)")
    plt.grid(alpha=0.3)
    plt.savefig("problema2_grafico.png", dpi=150, bbox_inches="tight")
    plt.close()
    print("Gráfico salvo em: problema2_grafico.png")
    print("Pela curva, a raiz está próxima de y ≈ 1,6 m.")

    # c) falsa posição (intervalo com troca de sinal)
    print(f"\nf(1.5) = {f2(1.5):.6f}   f(2.0) = {f2(2.0):.6f}  (há troca de sinal)")
    rows = falsa_posicao(f2, 1.5, 2.0, tol=0.1)
    df = pd.DataFrame(rows, columns=["i", "yl", "yu", "yr", "f(yr)", "ea (%)"])
    print("\nTabela de iterações (Falsa Posição):")
    print(df.to_string(index=False))

    y_raiz = rows[-1][3]
    print(f"\n>> Raiz aproximada: y = {y_raiz:.5f} m  ({len(rows)} iterações)")

    # d) explicação
    print("\nA Falsa Posição usa a reta secante entre os extremos (pondera pelo valor")
    print("de f), enquanto a Bissecção usa sempre o ponto médio geométrico, ignorando")
    print("f. Por isso convergem para valores intermediários diferentes a cada passo,")
    print("embora ambos preservem um intervalo que contém a raiz.")

    # e) profundidade final
    print(f"\n>> Profundidade final: y = {y_raiz:.4f} m = {y_raiz*100:.2f} cm")
    print("Essa profundidade deve ser comparada à altura das paredes do canal para")
    print("garantir folga de segurança (borda livre) contra transbordamento.")

    return y_raiz


# ======================================================================
# PROBLEMA 3 - Van der Waals (Newton-Raphson)
# ======================================================================

def problema3():
    imprime_titulo("PROBLEMA 3 - Gás real: Equação de Van der Waals (Newton-Raphson)")

    P, a, b_vdw, R, T = 10.0, 3.592, 0.04267, 0.08314, 300.0

    def f3(v):
        return (P + a / v ** 2) * (v - b_vdw) - R * T

    def df3(v):
        return P + a / v ** 2 - 2 * a * (v - b_vdw) / v ** 3

    print("Modelo: (P + a/v^2)*(v - b) = R*T")
    print("Equação f(v) = (P + a/v^2)*(v - b) - R*T = 0\n")

    # b) gráfico
    v_vals = np.linspace(0.5, 4.0, 400)
    plt.figure(figsize=(8, 5))
    plt.axhline(0, color="black", linewidth=0.8)
    plt.plot(v_vals, f3(v_vals), color="tab:red", linewidth=2)
    plt.xlabel("v (L/mol)")
    plt.ylabel("f(v)")
    plt.title("Problema 3 - f(v) x v (Van der Waals, CO2 300K 10bar)")
    plt.grid(alpha=0.3)
    plt.savefig("problema3_grafico.png", dpi=150, bbox_inches="tight")
    plt.close()
    print("Gráfico salvo em: problema3_grafico.png")
    print("A raiz fisicamente relevante está próxima de v ≈ 2,4 L/mol.")

    # c) v_ideal
    v_ideal = R * T / P
    print(f"\nv_ideal = R*T/P = {v_ideal:.6f} L/mol")
    print("Usar v0 = v_ideal é razoável pois, a pressões moderadas, o gás real não se")
    print("afasta muito do comportamento ideal, colocando a estimativa inicial já")
    print("numa vizinhança segura da raiz verdadeira.")

    # d) newton-raphson
    rows = newton_raphson(f3, df3, v_ideal, tol=1e-4)
    df = pd.DataFrame(rows, columns=["i", "vi", "f(vi)", "f'(vi)", "vi+1", "ea (%)"])
    print("\nTabela de iterações (Newton-Raphson):")
    print(df.to_string(index=False))

    v_raiz = rows[-1][4]
    print(f"\n>> Raiz aproximada: v = {v_raiz:.6f} L/mol  ({len(rows)} iterações)")

    # e) comparação
    delta_v = abs(v_raiz - v_ideal) / v_ideal * 100
    print(f"\nv (van der Waals) = {v_raiz:.6f} L/mol")
    print(f"v_ideal           = {v_ideal:.6f} L/mol")
    print(f"Diferença percentual Δv = {delta_v:.4f} %")
    print("Essa diferença (~4%) mostra que, mesmo a pressão moderada, o CO2 já se")
    print("desvia perceptivelmente do gás ideal, devido às forças intermoleculares")
    print("(parâmetro a) e ao volume próprio das moléculas (parâmetro b).")

    return v_raiz


# ======================================================================
# PROBLEMA 4 - Circuito com diodo (Secante)
# ======================================================================

def problema4():
    imprime_titulo("PROBLEMA 4 - Circuito com diodo: Equação de Shockley (Secante)")

    Vs, Rr, IS, nD, VT = 5.0, 1000.0, 1.0e-12, 1.7, 25.85e-3

    def ID_func(VD):
        return IS * (np.exp(VD / (nD * VT)) - 1)

    def IR_func(VD):
        return (Vs - VD) / Rr

    def f4(VD):
        return ID_func(VD) - IR_func(VD)

    print("Modelo: ID = IS*[exp(VD/(n*VT)) - 1]   e   IR = (Vs - VD)/R")
    print("No ponto de operação, ID = IR.")
    print("Equação f(VD) = IS*[exp(VD/(n*VT)) - 1] - (Vs - VD)/R = 0\n")

    VD_vals = np.linspace(0, 1.1, 400)

    # b.1) ID e IR juntos
    plt.figure(figsize=(8, 5))
    plt.plot(VD_vals, ID_func(VD_vals) * 1000, label="ID(VD) - diodo", color="tab:purple")
    plt.plot(VD_vals, IR_func(VD_vals) * 1000, label="IR(VD) - resistor", color="tab:orange")
    plt.xlabel("VD (V)")
    plt.ylabel("Corrente (mA)")
    plt.title("Problema 4 - ID(VD) e IR(VD)")
    plt.grid(alpha=0.3)
    plt.legend()
    plt.savefig("problema4_grafico_correntes.png", dpi=150, bbox_inches="tight")
    plt.close()
    print("Gráfico salvo em: problema4_grafico_correntes.png")

    # b.2) f(VD)
    plt.figure(figsize=(8, 5))
    plt.axhline(0, color="black", linewidth=0.8)
    plt.plot(VD_vals, f4(VD_vals) * 1000, color="tab:brown", linewidth=2)
    plt.xlabel("VD (V)")
    plt.ylabel("f(VD) (mA)")
    plt.title("Problema 4 - f(VD) x VD")
    plt.grid(alpha=0.3)
    plt.savefig("problema4_grafico_f.png", dpi=150, bbox_inches="tight")
    plt.close()
    print("Gráfico salvo em: problema4_grafico_f.png")

    print("\nSignificado físico da interseção: é o ponto de operação (quiescente) do")
    print("circuito — a tensão/corrente em que a corrente permitida pelo resistor")
    print("é igual à corrente conduzida pelo diodo para aquela tensão.")

    # c/d) secante
    print("\nValores iniciais: V0 = 0.95 V, V1 = 1.00 V")
    rows = secante(f4, 0.95, 1.00, tol=1e-4)
    df = pd.DataFrame(rows, columns=["i", "Vi-1", "Vi", "f(Vi-1)", "f(Vi)", "Vi+1", "ea (%)"])
    print("\nTabela de iterações (Secante):")
    print(df.to_string(index=False))

    VD_raiz = rows[-1][5]
    ID_final = ID_func(VD_raiz)
    print(f"\n>> VD = {VD_raiz:.6f} V")
    print(f">> ID = IR = {ID_final*1000:.4f} mA  ({len(rows)} iterações)")

    # e) comparação de métodos
    print("\nVantagem da Secante sobre Newton-Raphson: não exige calcular f'(x)")
    print("analiticamente — usa apenas duas avaliações de f por iteração.")
    print("Desvantagem: ao contrário da Falsa Posição, a Secante não preserva um")
    print("intervalo que garanta conter a raiz, podendo divergir em certas situações.")

    return VD_raiz


# ======================================================================
# EXECUÇÃO PRINCIPAL
# ======================================================================

if __name__ == "__main__":
    c_raiz = problema1()
    y_raiz = problema2()
    v_raiz = problema3()
    VD_raiz = problema4()

    imprime_titulo("RESUMO DOS RESULTADOS")
    resumo = pd.DataFrame([
        ["1 - Paraquedista", "Bissecção", "c (kg/s)", c_raiz],
        ["2 - Canal Manning", "Falsa Posição", "y (m)", y_raiz],
        ["3 - Van der Waals", "Newton-Raphson", "v (L/mol)", v_raiz],
        ["4 - Diodo", "Secante", "VD (V)", VD_raiz],
    ], columns=["Problema", "Método", "Grandeza", "Valor"])
    print(resumo.to_string(index=False))

    print("\nGráficos gerados na pasta atual:")
    print("  problema1_grafico.png")
    print("  problema2_grafico.png")
    print("  problema3_grafico.png")
    print("  problema4_grafico_correntes.png")
    print("  problema4_grafico_f.png")
