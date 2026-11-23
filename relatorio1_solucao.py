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

def bisseccao(f, a, b, eps1, eps2, vars_name=("a", "b", "x")):
    """Algoritmo 1 - Ruggiero (com impressão da tabela). Retorna (x, k)."""
    na, nb, nx = vars_name
    print(f"{'i':>3} | {na:>10} | {nb:>10} | {nx:>10} | {f'f({nx})':>11} | {'ea (%)':>10}")

    if (b - a) < eps1 or abs(f(a)) < eps2 or abs(f(b)) < eps2:
        x = a if abs(f(a)) <= abs(f(b)) else b
        print(f"{0:3d} | {a:10.5f} | {b:10.5f} | {x:10.5f} | {f(x):11.2e} | {'-':>10}")
        return x, 0

    k = 1
    M = f(a)
    x_old = None

    while True:
        x = (a + b) / 2
        ea_str = f"{abs((x - x_old)/x)*100:10.5f}" if x_old is not None else "-" * 10
        print(f"{k:3d} | {a:10.5f} | {b:10.5f} | {x:10.5f} | {f(x):11.2e} | {ea_str}")

        if M * f(x) > 0:
            a = x
        else:
            b = x

        if (b - a) < eps1:
            x_final = (a + b) / 2
            ea_str = f"{abs((x_final - x)/x_final)*100:10.5f}"
            print(f"{k+1:3d} | {a:10.5f} | {b:10.5f} | {x_final:10.5f} | {f(x_final):11.2e} | {ea_str}")
            return x_final, k

        x_old = x
        k += 1


def falsa_posicao(f, a, b, eps1, eps2, vars_name=("a", "b", "x")):
    """Algoritmo 2 - Ruggiero (com impressão da tabela). Retorna (x, k)."""
    na, nb, nx = vars_name
    print(f"{'i':>3} | {na:>10} | {nb:>10} | {nx:>10} | {f'f({nx})':>11} | {'ea (%)':>10}")

    if (b - a) < eps1 or abs(f(a)) < eps2 or abs(f(b)) < eps2:
        x = a if abs(f(a)) <= abs(f(b)) else b
        print(f"{0:3d} | {a:10.5f} | {b:10.5f} | {x:10.5f} | {f(x):11.2e} | {'-':>10}")
        return x, 0

    k = 1
    M = f(a)
    x_old = None

    while True:
        x = (a * f(b) - b * f(a)) / (f(b) - f(a))
        ea_str = f"{abs((x - x_old)/x)*100:10.5f}" if x_old is not None else "-" * 10
        print(f"{k:3d} | {a:10.5f} | {b:10.5f} | {x:10.5f} | {f(x):11.2e} | {ea_str}")

        if abs(f(x)) < eps2:
            return x, k

        if M * f(x) > 0:
            a = x
        else:
            b = x

        if (b - a) < eps1:
            x_final = (a + b) / 2
            ea_str = f"{abs((x_final - x)/x_final)*100:10.5f}"
            print(f"{k+1:3d} | {a:10.5f} | {b:10.5f} | {x_final:10.5f} | {f(x_final):11.2e} | {ea_str}")
            return x_final, k

        x_old = x
        k += 1


def newton_raphson(f, df, x0, eps1, eps2, var_name="x"):
    """Algoritmo 4 - Ruggiero (com impressão da tabela). Retorna (x, k)."""
    nv = var_name
    print(f"{'i':>3} | {f'{nv}i':>10} | {f'f({nv}i)':>11} | {f'f\\\'({nv}i)':>11} | {f'{nv}i+1':>10} | {'ea (%)':>10}")

    if abs(f(x0)) < eps1:
        print(f"{0:3d} | {x0:10.5f} | {f(x0):11.2e} | {df(x0):11.2e} | {'-':>10} | {'-':>10}")
        return x0, 0

    k = 1

    while True:
        x1 = x0 - f(x0) / df(x0)
        ea = abs((x1 - x0) / x1) * 100
        print(f"{k:3d} | {x0:10.5f} | {f(x0):11.2e} | {df(x0):11.2e} | {x1:10.5f} | {ea:10.5f}")

        if abs(f(x1)) < eps1 or abs(x1 - x0) < eps2:
            return x1, k

        x0 = x1
        k += 1


def secante(f, x0, x1, eps1, eps2, var_name="x"):
    """Algoritmo 5 - Ruggiero (com impressão da tabela). Retorna (x, k)."""
    nv = var_name
    print(f"{'i':>3} | {f'{nv}i-1':>10} | {f'{nv}i':>10} | {f'f({nv}i-1)':>11} | {f'f({nv}i)':>11} | {f'{nv}i+1':>10} | {'ea (%)':>10}")

    if abs(f(x0)) < eps1:
        return x0, 0

    if abs(f(x1)) < eps1 or abs(x1 - x0) < eps2:
        return x1, 0

    k = 1

    while True:
        x2 = x1 - f(x1) / (f(x1) - f(x0)) * (x1 - x0)
        ea = abs((x2 - x1) / x2) * 100
        print(f"{k:3d} | {x0:10.5f} | {x1:10.5f} | {f(x0):11.2e} | {f(x1):11.2e} | {x2:10.5f} | {ea:10.5f}")

        if abs(f(x2)) < eps1 or abs(x2 - x1) < eps2:
            return x2, k

        x0 = x1
        x1 = x2
        k += 1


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
    print("\nTabela de iterações (Bissecção):")
    c_raiz, k = bisseccao(f1, 10, 20, eps1=0.5, eps2=1e-4, vars_name=("cl", "cu", "cr"))
    print(f"\n>> Raiz aproximada: c = {c_raiz:.4f} kg/s  ({k} iterações)")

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
    print("\nTabela de iterações (Falsa Posição):")
    y_raiz, k = falsa_posicao(f2, 1.5, 2.0, eps1=0.001, eps2=1e-4, vars_name=("yl", "yu", "yr"))
    print(f"\n>> Raiz aproximada: y = {y_raiz:.5f} m  ({k} iterações)")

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
    print("\nTabela de iterações (Newton-Raphson):")
    v_raiz, k = newton_raphson(f3, df3, v_ideal, eps1=1e-4, eps2=1e-4, var_name="v")
    print(f"\n>> Raiz aproximada: v = {v_raiz:.6f} L/mol  ({k} iterações)")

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
    print("\nTabela de iterações (Secante):")
    VD_raiz, k = secante(f4, 0.95, 1.00, eps1=1e-6, eps2=1e-4, var_name="V")
    ID_final = ID_func(VD_raiz)
    print(f"\n>> VD = {VD_raiz:.6f} V")
    print(f">> ID = IR = {ID_final*1000:.4f} mA  ({k} iterações)")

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
