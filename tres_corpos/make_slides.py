"""Gera a apresentação (PDF) do Trabalho 2 no template UFPel."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "_assets"))
sys.path.insert(0, HERE)
import config as cfg
from beamer_ufpel import Deck, build, LM, RM, BLUE
import tres_corpos as tc
import figuras

FIG = lambda n: os.path.join(HERE, "figuras", n)
fmt = lambda x, d=4: f"{x:.{d}f}".replace(".", ",")


def sci(x, d=1):
    m, e = f"{x:.{d}e}".split("e")
    e = int(e)
    return m.replace(".", ",") if e == 0 else f"{m.replace('.', ',')}×10<super>{e}</super>"


SECOES = ["O Problema dos Três Corpos", "O Método de Runge-Kutta (RK4)", "Desenvolvimento", "Implementação"]

AUTOR = "Edmar Jacinto Domingos Francisco"
AUTOR_CURTO = "Edmar J. D. Francisco"


def main():
    res = figuras.gerar()
    out = os.path.join(HERE, "Trabalho2_TresCorpos.pdf")
    t_e, Ye = res["euler"]
    _, Yk = res["rk4"]
    k_T = int(round(tc.OITO_T / (t_e[1] - t_e[0])))
    ret_e = float(((Ye[k_T] - tc.OITO_Y0) ** 2).sum() ** 0.5)
    ret_k = float(((Yk[k_T] - tc.OITO_Y0) ** 2).sum() ** 0.5)
    h = t_e[1] - t_e[0]
    pe, pr = res["ordens"]
    ce, cr = res["conv_e"], res["conv_r"]

    d = Deck(out, "O Problema dos Três Corpos", "Três Corpos — EDOs",
             AUTOR, AUTOR_CURTO, cfg.INSTITUICAO, cfg.DATA,
             subtitle="Solução numérica pelo método de Runge-Kutta de 4ª ordem")

    d.add(lambda d: d.title_page())
    d.add(lambda d: d._toc())

    # ================================================================== 1. Problema
    d.section(SECOES[0])

    def s(d):
        d.frame("O que é o problema dos três corpos?")
        t = d.text("Dadas as <b>posições</b>, as <b>velocidades</b> e as <b>massas</b> de três corpos que se "
                   "atraem apenas pela gravidade, determinar o <b>movimento</b> de cada um em qualquer "
                   "instante futuro.", 40)
        t = d.bullets([
            "<b>Origem:</b> Newton (<i>Principia</i>, 1687) resolveu o caso de <b>dois corpos</b>: as órbitas "
            "são cônicas (elipses de Kepler). Ao tratar o sistema Sol–Terra–Lua, não conseguiu "
            "uma solução geral.",
            "<b>Séc. XVIII–XIX:</b> Euler, Lagrange, Laplace e outros acharam apenas <b>casos particulares</b>.",
            "<b>1887:</b> o rei Oscar II da Suécia ofereceu um prêmio a quem resolvesse o problema.",
            "<b>1890 — Poincaré:</b> mostrou que <b>não existe solução geral em forma fechada</b> "
            "e descobriu o comportamento que hoje chamamos de <b>caos</b>.",
        ], t + 6, gap=3.5)
        d.text("Até hoje é o exemplo clássico de sistema dinâmico não linear e caótico.", t + 4,
               size=8.6, color=BLUE)
    d.add(s)

    def s(d):
        d.frame("Modelo físico: Lei da Gravitação de Newton")
        t = d.text("Hipóteses: três <b>massas pontuais</b> m<sub>1</sub>, m<sub>2</sub>, m<sub>3</sub>, "
                   "movimento no <b>plano</b>, apenas forças gravitacionais mútuas. "
                   "Pela 2ª lei de Newton, para cada corpo i = 1, 2, 3:", 40)
        t = d.equation(r"m_i\,\ddot{\mathbf{r}}_i = \sum_{j \neq i} G\,m_i m_j\,"
                       r"\frac{\mathbf{r}_j - \mathbf{r}_i}{|\mathbf{r}_j - \mathbf{r}_i|^3}", t + 6, size=13)
        d.bullets([
            "<b>r</b><sub>i</sub> é a posição do corpo i e G a constante gravitacional; a força cai com "
            "1/r<super>2</super> e aponta de um corpo para o outro.",
            "São <b>3 EDOs vetoriais de 2ª ordem</b>, <b>acopladas</b> (cada aceleração depende das três "
            "posições) e <b>não lineares</b> (termo |<b>r</b><sub>j</sub> − <b>r</b><sub>i</sub>|<super>3</super> "
            "no denominador).",
            "Quando dois corpos se aproximam, a força cresce muito e a solução varia rapidamente "
            "nesses instantes.",
        ], t + 8, size=9.2, gap=3)
    d.add(s)

    def s(d):
        d.frame("O que se conserva — e por que não basta")
        t = d.text("A solução exata deve preservar as grandezas clássicas da mecânica:", 40)
        t = d.block("Integrais primeiras",
                    "<b>Energia total</b> (cinética + potencial), <b>momento linear</b> e "
                    "<b>momento angular</b> totais, e o movimento uniforme do centro de massa.",
                    t + 5, "remark",
                    eqs=[r"E = \sum_i \frac{1}{2} m_i |\mathbf{v}_i|^2 - \sum_{i<j}\frac{G m_i m_j}"
                         r"{|\mathbf{r}_i - \mathbf{r}_j|} = \mathrm{constante}"])
        d.bullets([
            "No plano o sistema tem <b>12 variáveis</b>; as leis de conservação dão poucas "
            "equações: para dois corpos elas bastam para integrar, para três <b>não</b>.",
            "<b>Caos:</b> condições iniciais quase iguais geram trajetórias completamente diferentes "
            "depois de algum tempo — pequenos erros crescem muito rápido.",
            "Logo, a forma geral de obter o movimento é <b>integrar numericamente</b>; "
            "as grandezas conservadas servem para <b>verificar</b> a solução.",
        ], t + 7, size=9.0, gap=3)
    d.add(s)

    def s(d):
        d.frame("Soluções particulares conhecidas")
        t = d.bullets([
            "<b>Euler (1767):</b> os três corpos sempre <b>alinhados</b> numa reta, girando juntos.",
            "<b>Lagrange (1772):</b> corpos nos vértices de um <b>triângulo equilátero</b> que gira — "
            "origem dos pontos L4 e L5 (onde ficam os asteroides troianos de Júpiter).",
            "<b>Problema restrito:</b> um dos corpos tem massa desprezível (ex.: nave no sistema "
            "Terra–Lua); usado no planejamento de missões espaciais.",
            "<b>Órbita em oito (Moore, 1993; Chenciner & Montgomery, 2000):</b> três massas iguais "
            "se perseguem sobre uma mesma curva em forma de “8”.",
        ], 42, gap=4)
        d.block("Caso estudado neste trabalho",
                "A <b>órbita em oito</b> com G = m<sub>1</sub> = m<sub>2</sub> = m<sub>3</sub> = 1 e período "
                "<b>T ≈ 6,3259</b>: é periódica, então após um período os corpos devem "
                "voltar exatamente ao ponto de partida — um ótimo teste para o método numérico.",
                t + 6, "example")
    d.add(s)

    def s(d):
        d.frame("Formulação: problema de valor inicial (PVI)")
        t = d.text("Fazendo <b>v</b><sub>i</sub> = <b>r</b>'<sub>i</sub>, cada EDO de 2ª ordem vira duas de 1ª "
                   "ordem. Vetor de estado com <b>12 incógnitas</b>:", 40)
        t = d.equation(r"\mathbf{y} = (x_1, y_1, x_2, y_2, x_3, y_3,\ \dot x_1, \dot y_1, \dots, \dot y_3)",
                       t + 4, size=10.5)
        t = d.equation(r"\mathbf{y}' = \mathbf{f}(t, \mathbf{y}) = "
                       r"\left(\ \mathbf{v}_i\ ,\ \sum_{j\neq i} G m_j \frac{\mathbf{r}_j-\mathbf{r}_i}"
                       r"{|\mathbf{r}_j-\mathbf{r}_i|^3}\ \right),\qquad \mathbf{y}(0) = \mathbf{y}_0",
                       t + 6, size=10.5)
        top = t + 8
        rows = [["", "posição", "velocidade"],
                ["m<sub>1</sub>", "( 0,9700; −0,2431)", "( 0,4662;  0,4324)"],
                ["m<sub>2</sub>", "(−0,9700;  0,2431)", "( 0,4662;  0,4324)"],
                ["m<sub>3</sub>", "( 0; 0)", "(−0,9324; −0,8647)"]]
        tt = d.table(rows, top + 4, [24, 82, 82], left=LM, size=7.8)
        d.text("Condições iniciais da órbita em oito (8 casas decimais no código).",
               tt + 4, width=190, size=7.4)
        d.image(FIG("ci_oito.png"), top - 2, left=232, width=190)
    d.add(s)

    # ================================================================== 2. RK4
    d.section(SECOES[1])

    def s(d):
        d.frame("Ideia: de Taylor a Runge-Kutta")
        t = d.text("Queremos avançar a solução de <b>y</b>' = <b>f</b>(t, <b>y</b>) de t<sub>k</sub> para "
                   "t<sub>k+1</sub> = t<sub>k</sub> + h. Pela série de Taylor:", 40)
        t = d.equation(r"\mathbf{y}(t_k + h) = \mathbf{y}_k + h\,\mathbf{y}'_k + \frac{h^2}{2}\mathbf{y}''_k"
                       r" + \frac{h^3}{6}\mathbf{y}^{(3)}_k + \frac{h^4}{24}\mathbf{y}^{(4)}_k + O(h^5)",
                       t + 6, size=11)
        d.bullets([
            "Truncar no termo h dá o método de <b>Euler</b> (ordem 1): barato, mas pouco preciso.",
            "Usar mais termos aumenta a precisão, mas exige <b>derivadas de f</b> (y'', y''', …) — "
            "para os três corpos isso é muito trabalhoso.",
            "<b>Ideia de Runge (1895) e Kutta (1901):</b> trocar as derivadas por <b>várias avaliações "
            "de f</b> em pontos dentro do passo, combinadas com pesos escolhidos para que o resultado "
            "<b>coincida com Taylor até h<super>4</super></b>.",
        ], t + 8, gap=3.5)
    d.add(s)

    def s(d):
        d.frame("O método RK4 clássico")
        t = d.text("Em cada passo calcula <b>4 inclinações</b> e faz uma média ponderada:", 38)
        top = t + 4
        eqs = [r"\mathbf{k}_1 = \mathbf{f}(t_k,\ \mathbf{y}_k)",
               r"\mathbf{k}_2 = \mathbf{f}(t_k + \frac{h}{2},\ \mathbf{y}_k + \frac{h}{2}\mathbf{k}_1)",
               r"\mathbf{k}_3 = \mathbf{f}(t_k + \frac{h}{2},\ \mathbf{y}_k + \frac{h}{2}\mathbf{k}_2)",
               r"\mathbf{k}_4 = \mathbf{f}(t_k + h,\ \mathbf{y}_k + h\,\mathbf{k}_3)"]
        y = top
        for e in eqs:
            y = d.equation(e, y + 3, size=10.5, left=LM + 6)
        d.equation(r"\mathbf{y}_{k+1} = \mathbf{y}_k + \frac{h}{6}\,(\mathbf{k}_1 + 2\mathbf{k}_2"
                   r" + 2\mathbf{k}_3 + \mathbf{k}_4)", top + 26, size=11.5, cx=330)
        d.bullets(["<b>k<sub>1</sub></b>: inclinação no <b>início</b> do passo (a mesma de Euler).",
                   "<b>k<sub>2</sub></b>: inclinação no <b>meio</b> do passo, chegando lá com k<sub>1</sub>.",
                   "<b>k<sub>3</sub></b>: de novo no <b>meio</b>, agora usando a estimativa melhor k<sub>2</sub>.",
                   "<b>k<sub>4</sub></b>: inclinação no <b>fim</b> do passo, chegando lá com k<sub>3</sub>.",
                   "As inclinações do meio recebem <b>peso 2</b>: soma dos pesos 1 + 2 + 2 + 1 = 6."],
                  y + 8, size=9.0, gap=2)
    d.add(s)

    def s(d):
        d.frame("Por que esses pesos? Precisão do RK4")
        t = d.text("Se f depende só de t, o RK4 vira a <b>regra de Simpson</b> aplicada à integral "
                   "(k<sub>2</sub> e k<sub>3</sub> são duas estimativas do meio: 2 + 2 = 4):", 40)
        t = d.equation(r"\mathbf{y}_{k+1} = \mathbf{y}_k + \int_{t_k}^{t_k+h} \mathbf{f}\,dt \;\approx\;"
                       r"\mathbf{y}_k + \frac{h}{6}\left[\mathbf{f}(t_k) + 4\,\mathbf{f}(t_k+\frac{h}{2})"
                       r" + \mathbf{f}(t_k+h)\right]", t + 6, size=10.5)
        rows = [["", "Euler", "RK4"],
                ["erro local (por passo)", "O(h<super>2</super>)", "O(h<super>5</super>)"],
                ["erro global (acumulado)", "O(h)", "O(h<super>4</super>)"],
                ["avaliações de f por passo", "1", "4"],
                ["efeito de dividir h por 2", "erro ÷ 2", "erro ÷ 16"]]
        tt = d.table(rows, t + 10, [118, 70, 70], size=8.2, first_col_left=True)
        d.text("Custa 4× mais por passo, mas permite passos muito maiores com o mesmo erro.",
               tt + 8, size=8.8, color=BLUE, align=1)
    d.add(s)

    def s(d):
        d.frame("RK4 aplicado aos três corpos")
        t = d.text("O método é o mesmo para um sistema: <b>y</b> e cada <b>k</b> são vetores de 12 "
                   "componentes. Algoritmo:", 40)
        t = d.bullets([
            "Defina <b>y</b><sub>0</sub> (posições e velocidades iniciais), as massas, o passo h e o"
             " número de passos n&nbsp;=&nbsp;t<sub>f</sub>/h.",
            "Para k = 0, 1, …, n − 1:",
            "- calcule <b>k</b><sub>1</sub>, <b>k</b><sub>2</sub>, <b>k</b><sub>3</sub>, <b>k</b><sub>4</sub> "
            "chamando a função <b>f</b> (cada chamada calcula as distâncias entre os 3 pares de "
            "corpos e as acelerações gravitacionais);",
            "- atualize <b>y</b><sub>k+1</sub> = <b>y</b><sub>k</sub> + h/6 (<b>k</b><sub>1</sub> + "
            "2<b>k</b><sub>2</sub> + 2<b>k</b><sub>3</sub> + <b>k</b><sub>4</sub>).",
            "Ao final, extraia as trajetórias e calcule a energia E(t) em cada instante.",
        ], t + 6, gap=3)
        d.block("Para comparar",
                "Resolvemos o mesmo problema com o método de <b>Euler</b> "
                "(<b>y</b><sub>k+1</sub> = <b>y</b><sub>k</sub> + h <b>f</b>(t<sub>k</sub>, <b>y</b><sub>k</sub>)), "
                "com o mesmo h, para mostrar a vantagem do RK4.", t + 4, "info", size=9.0)
    d.add(s)

    # ================================================================== 3. Desenvolvimento
    d.section(SECOES[2])

    def s(d):
        d.frame("Como validar sem solução exata?")
        t = d.text("Usamos propriedades físicas e matemáticas que a solução verdadeira deve ter:", 40)
        t = d.block("1. Conservação da energia",
                    "A energia total E deve ser constante; medimos o desvio relativo "
                    "|E(t) − E<sub>0</sub>| / |E<sub>0</sub>|.",
                    t + 6, "remark")
        t = d.block("2. Periodicidade",
                    "Após um período T a órbita em oito volta ao estado inicial: y(T) = y(0).",
                    t + 5, "example")
        d.block("3. Ordem de convergência",
                "Comparando com uma solução de referência (RK4, h = T/20000), o erro deve cair "
                "como h<super>p</super>: inclinação p no gráfico log-log.", t + 5, "info")
    d.add(s)

    def s(d):
        d.frame(f"Trajetórias — mesmo passo h ≈ {fmt(h, 4)}, 3 períodos")
        t = d.image(FIG("trajetorias.png"), 36, cx=226.77, width=360)
        d.block("Resultado",
                f"Erro de fechamento após 1 período |y(T) − y(0)|: Euler = <b>{fmt(ret_e, 2)}</b> "
                f"(a órbita se desfaz) × RK4 = <b>{sci(ret_k)}</b> (no nível da precisão das "
                "condições iniciais).", t + 4, "example", right=412)
    d.add(s)

    def s(d):
        d.frame("Conservação da energia")
        d.image(FIG("energia.png"), 40, left=LM - 4, width=225)
        d.bullets([f"E<sub>0</sub> = {fmt(res['E0'], 5)}.",
                   f"<b>Euler</b>: desvio de até <b>{fmt(100 * res['euler_dE'].max(), 0)}%</b> em 3 períodos — "
                   "erro sistemático, a energia “vaza”.",
                   f"<b>RK4</b>: desvio máximo de <b>{sci(res['rk4_dE'].max())}</b> com o mesmo h.",
                   "Os picos ocorrem quando dois corpos se aproximam (forças e acelerações maiores)."],
                  50, left=252, width=175, size=8.6, gap=5)
    d.add(s)

    def s(d):
        d.frame("Ordem de convergência e custo")
        d.image(FIG("convergencia.png"), 38, left=LM - 4, width=222)
        rows = [["", "passos", "aval. de f", "erro em t = T"],
                ["Euler", f"{round(tc.OITO_T / ce[-1, 0]):d}", f"{round(tc.OITO_T / ce[-1, 0]):d}", sci(ce[-1, 1])],
                ["RK4", f"{round(tc.OITO_T / cr[0, 0]):d}", f"{4 * round(tc.OITO_T / cr[0, 0]):d}", sci(cr[0, 1])]]
        t = d.table(rows, 46, [32, 42, 50, 62], left=243, size=7.8)
        d.bullets([f"Inclinações observadas: <b>{fmt(pe, 2)}</b> (Euler) e <b>{fmt(pr, 2)}</b> (RK4), "
                   "como prevê a teoria (1 e 4).",
                   f"RK4 é ~{ce[-1, 1] / cr[0, 1]:,.0f}× mais preciso usando "
                   f"{round(tc.OITO_T / ce[-1, 0]) / (4 * round(tc.OITO_T / cr[0, 0])):.0f}× menos "
                   "avaliações de f.".replace(",", "."),
                   "Ordem alta compensa o custo maior por passo."],
                  t + 10, left=243, width=185, size=8.4, gap=4)
    d.add(s)

    def s(d):
        d.frame("Limitação: encontros próximos (problema Pitagórico)")
        t = d.image(FIG("pitagorico.png"), 35, cx=226.77, width=350)
        d.block("Passo fixo não basta",
                "Massas 3, 4 e 5 partindo do repouso (Burrau, 1913). Em t ≈ 1,88 dois corpos passam a "
                "≈ 0,01 de distância (~300× mais perto que no início): a força (proporcional a 1/r<super>2</super>) cresce "
                "~10<super>5</super> vezes e mesmo o RK4 com h = 2·10<super>-4</super> perde a conservação de "
                "energia. Solução: <b>passo adaptativo</b> ou regularização.", t + 3, "alert", right=412, size=8.6)
    d.add(s)

    def s(d):
        d.frame("Conclusões")
        d.bullets([
            "O problema dos três corpos não tem solução geral fechada: foi reescrito como um "
            "<b>PVI de 12 EDOs de 1ª ordem</b> e integrado numericamente.",
            "<b>RK4</b>: ordem 4 confirmada numericamente "
            f"(inclinação {fmt(pr, 2)}); conserva a energia em ~10<super>-8</super> e fecha a órbita em oito.",
            "<b>Euler</b> (comparação): simples e barato, mas de ordem 1; a energia deriva "
            f"{fmt(100 * res['euler_dE'].max(), 0)}% e a órbita se desfaz.",
            "Sem solução exata, a validação foi feita por <b>energia</b>, <b>periodicidade</b> e "
            "<b>ordem de convergência</b>.",
            "Encontros próximos exigem passo adaptativo — próximo passo natural do trabalho.",
        ], 46, gap=6)
    d.add(s)

    # ================================================================== 4. Implementação
    d.section(SECOES[3])

    def s(d):
        d.frame("Implementação")
        t = d.text("Todo o código em Python/NumPy, com os métodos implementados do zero "
                   "(sem SciPy):", 40)
        t = d.bullets([f'Repositório: <font color="#00418C"><u><a href="{cfg.REPO_URL}">{cfg.REPO_URL}</a></u></font>',
                       f'Colab: <font color="#00418C"><u><a href="{cfg.colab_url("tres_corpos/tres_corpos.ipynb")}">'
                       f'tres_corpos/tres_corpos.ipynb</a></u></font>'], t + 6)
        d.block("Estrutura", "<font face='Courier' size='8'>tres_corpos.py</font> — f() (forças), euler(), rk4(), "
                "energia() e resolver()<br/>"
                "<font face='Courier' size='8'>figuras.py</font> — gráficos &nbsp;·&nbsp; "
                "<font face='Courier' size='8'>tres_corpos.ipynb</font> — notebook executável no Colab",
                t + 10, "remark")
        d.text("<b>Referências:</b> Ruggiero & Lopes, <i>Cálculo Numérico</i>; Burden & Faires, "
               "<i>Análise Numérica</i>; Chenciner & Montgomery, <i>Annals of Mathematics</i> 152 (2000); "
               "Burrau (1913); Szebehely & Peters, <i>Astron. J.</i> 72 (1967).", 196, width=375, size=7.8)
    d.add(s)

    build(d, SECOES)
    print("gerado:", out)


if __name__ == "__main__":
    main()
