"""
Dados da capa e do repositório. Depois de editar, rode:  python3 make_slides.py
"""
# Nomes que aparecem na capa (4 integrantes)
AUTORES = ["Edmar Jacinto Domingos Francisco", "Maria Luiza Batista Prata", "Milena Alves Ferreira", "Sandro Frizon Junior"]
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
