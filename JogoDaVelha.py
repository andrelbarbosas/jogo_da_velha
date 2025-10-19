# Função para exibir o tabuleiro
def exibir_tabuleiro(tabuleiro):
    print("\nTabuleiro:")
    for linha in tabuleiro:
        print(" | ".join(linha))
        print("-" * 9)

# Função para verificar se houve um vencedor
def verificar_vencedor(tabuleiro, jogador):
    # Verifica linhas, colunas e diagonais
    for i in range(3):
        if all([celula == jogador for celula in tabuleiro[i]]):  # Linha
            return True
        if all([tabuleiro[j][i] == jogador for j in range(3)]):  # Coluna
            return True
    if all([tabuleiro[i][i] == jogador for i in range(3)]):      # Diagonal principal
        return True
    if all([tabuleiro[i][2 - i] == jogador for i in range(3)]):  # Diagonal secundária
        return True
    return False

# Função para verificar se houve empate
def verificar_empate(tabuleiro):
    return all([celula in ['X', 'O'] for linha in tabuleiro for celula in linha])

# Função para verificar se uma jogada é válida
def jogada_valida(tabuleiro, linha, coluna):
    return 0 <= linha < 3 and 0 <= coluna < 3 and tabuleiro[linha][coluna] == " "

# Loop principal do jogo
def jogar():
    tabuleiro = [[" " for _ in range(3)] for _ in range(3)]
    jogador_atual = "X"

    while True:
        exibir_tabuleiro(tabuleiro)
        print(f"Jogador {jogador_atual}, é sua vez.")

        try:
            linha = int(input("Escolha a linha (0, 1 ou 2): "))
            coluna = int(input("Escolha a coluna (0, 1 ou 2): "))
        except ValueError:
            print("Entrada inválida. Use números de 0 a 2.")
            continue

        if not jogada_valida(tabuleiro, linha, coluna):
            print("Jogada inválida. Tente novamente.")
            continue

        tabuleiro[linha][coluna] = jogador_atual

        if verificar_vencedor(tabuleiro, jogador_atual):
            exibir_tabuleiro(tabuleiro)
            print(f"Parabéns! Jogador {jogador_atual} venceu!")
            break

        if verificar_empate(tabuleiro):
            exibir_tabuleiro(tabuleiro)
            print("Empate! O tabuleiro está cheio.")
            break

        jogador_atual = "O" if jogador_atual == "X" else "X"

# Inicia o jogo
jogar()