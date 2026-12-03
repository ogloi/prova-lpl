import os

ARQUIVO = "musicas.txt"


def ler_registros():
    """Lê o arquivo musicas.txt e retorna uma lista de tuplas (duracao, genero)."""
    if not os.path.exists(ARQUIVO):
        return []

    registros = []
    with open(ARQUIVO, "r", encoding="utf-8") as f:
        for linha in f:
            linha = linha.strip()
            if linha:
                partes = linha.split(";")
                if len(partes) == 2:
                    duracao = int(partes[0])
                    genero = partes[1]
                    registros.append((duracao, genero))
    return registros

def cadastrar_musica():
    while True:
        entrada_duracao = input(
            "Informe a duração da música em segundos (30 a 900): "
        ).strip()
        try:
            duracao = int(entrada_duracao)
            if 30 <= duracao <= 900:
                break
            print("Duração fora do intervalo! Digite um valor entre 30 e 900.")
        except ValueError:
            print("Entrada inválida! Digite apenas números inteiros.")

    generos = {"1": "Rock", "2": "Pop", "3": "Sertanejo", "4": "MPB"}
