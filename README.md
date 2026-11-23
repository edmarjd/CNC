# Cálculo Numérico Computacional — UFPel

Implementações em Python dos métodos e relatórios da disciplina.

| Pasta / arquivo | Conteúdo |
|---|---|
| `metodo1.py` … `metodo4.py`, `relatorio1_solucao.py` | Relatório 1 — zeros de funções (Bissecção, Falsa Posição, Newton-Raphson, Secante) |
| `Cholesky.py`, `Gauss-Jacobi.py`, `SEMA4.PY` | Sistemas lineares |
| `Relatorio3/` | Interpolação (Lagrange, Newton, Spline) e ajuste de curvas |
| `Relatorio 4/` | Integração numérica |
| `tres_corpos/` | Trabalho 2 — Problema dos Três Corpos com Runge-Kutta (RK4) |

## Trabalho 2 — Três Corpos

- Notebook no Colab: [abrir](https://colab.research.google.com/github/edmarjd/CNC/blob/main/tres_corpos/tres_corpos.ipynb)
- Apresentação: [`tres_corpos/Trabalho2_TresCorpos.pdf`](tres_corpos/Trabalho2_TresCorpos.pdf)

```bash
cd tres_corpos
python3 tres_corpos.py      # executa a simulação
python3 make_slides.py      # gera figuras e o PDF da apresentação
python3 make_notebook.py    # regenera o notebook a partir de tres_corpos.py
```

Dependências: `numpy`, `matplotlib`, `pandas`, `reportlab`.
