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
    
    while True:
        print("\nGênero musical:")
        print("1. Rock")
        print("2. Pop")
        print("3. Sertanejo")
        print("4. MPB")
        escolha = input("Escolha: ").strip()

        if escolha in generos:
            genero_escolhido = generos[escolha]
            break
        print("Opção inválida! Escolha de 1 a 4.")

    with open(ARQUIVO, "a", encoding="utf-8") as f:
        f.write(f"{duracao};{genero_escolhido}\n")

    print("Música cadastrada com sucesso!")

def listar_musicas():
    registros = ler_registros()

    if not registros:
        print("Nenhuma música cadastrada.")
        return

    print("\n==== MÚSICAS CADASTRADAS ====")
    for indice, (duracao, genero) in enumerate(registros, start=1):
        print(
            f"Música {indice} - Duração: {duracao} segundos - Gênero: {genero}"
        )

def consultar_estatisticas():
    registros = ler_registros()

    if not registros:
        print("Nenhuma música cadastrada.")
        return

    total = len(registros)
    contagem_generos = {"Rock": 0, "Pop": 0, "Sertanejo": 0, "MPB": 0}

    mais_longa = registros[0]
    mais_curta = registros[0]

    for duracao, genero in registros:
        if genero in contagem_generos:
            contagem_generos[genero] += 1

        if duracao > mais_longa[0]:
            mais_longa = (duracao, genero)
        if duracao < mais_curta[0]:
            mais_curta = (duracao, genero)

    print("\n==== ESTATÍSTICAS ====")
    print(f"Total de músicas: {total}")
    print(f"Rock: {contagem_generos['Rock']}")
    print(f"Pop: {contagem_generos['Pop']}")
    print(f"Sertanejo: {contagem_generos['Sertanejo']}")
    print(f"MPB: {contagem_generos['MPB']}")
    print("Música mais longa:")
    print(f"Duração: {mais_longa[0]} segundos")
    print(f"Gênero: {mais_longa[1]}")
    print("Música mais curta:")
    print(f"Duração: {mais_curta[0]} segundos")
    print(f"Gênero: {mais_curta[1]}")

def main():
    while True:
        print("\n==== SISTEMA DE PROGRAMAÇÃO DA RÁDIO ====")
        print("1. Cadastrar música")
        print("2. Listar músicas")
        print("3. Consultar estatísticas")
        print("4. Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_musica()
        elif opcao == "2":
            listar_musicas()
        elif opcao == "3":
            consultar_estatisticas()
        elif opcao == "4":
            print("Encerrando o sistema. Até logo!")
            break
        else:
            print("Opção inválida! Escolha uma opção de 1 a 4.")


if __name__ == "__main__":
    main()
