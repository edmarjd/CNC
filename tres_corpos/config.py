"""
Dados da capa e do repositório. Depois de editar, rode:  python3 make_slides.py
"""
# Nomes que aparecem na capa (até 5 integrantes)
AUTORES = ["Integrante 1", "Integrante 2", "Integrante 3", "Integrante 4", "Integrante 5"]
# Versão curta para o rodapé
AUTORES_CURTO = "Grupo X"

INSTITUICAO = ["Cálculo Numérico Computacional — Turma T2",
               "Universidade Federal de Pelotas"]
DATA = "Pelotas, novembro de 2026"

# Repositório com a implementação
GITHUB_USER = "edmarjd"
REPO = "CNC"
REPO_URL = f"https://github.com/{GITHUB_USER}/{REPO}"


def colab_url(caminho_notebook):
    return f"https://colab.research.google.com/github/{GITHUB_USER}/{REPO}/blob/main/{caminho_notebook}"
