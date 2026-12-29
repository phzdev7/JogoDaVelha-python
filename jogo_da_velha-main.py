def mostrar_tabuleiro(tab):
    for linha in tab:
        print("    |    ".join(linha))


# VERIFICA LINHAS, COLUNAS E DIAGONAIS
def verificar_vitoria(tab, jogador):

    # Verifica linhas
    for i in range(3):
        if tab[i][0] == jogador and tab[i][1] == jogador and tab[i][2] == jogador:
            return True

    # Verifica colunas
    for i in range(3):
        if tab[0][i] == jogador and tab[1][i] == jogador and tab[2][i] == jogador:
            return True

    # Verifica diagonais
    if tab[0][0] == jogador and tab[1][1] == jogador and tab[2][2] == jogador:
        return True

    if tab[0][2] == jogador and tab[1][1] == jogador and tab[2][0] == jogador:
        return True

    return False


# TABULEIRO
tabuleiro = [
    ["1", "2", "3"],
    ["4", "5", "6"],
    ["7", "8", "9"]
]

jogador_atual = "X"

# TOTAL DE RODADAS
for rodada in range(9):

    mostrar_tabuleiro(tabuleiro)

    escolha = input(f'Jogador {jogador_atual}, escolha uma posição (1-9): ')

    # VERIFICA SE A ENTRADA É UM NÚMERO
    if not escolha.isdigit():
        print("Digite apenas números!")
        continue

    pos = int(escolha) - 1

    # VERIFICA SE A POSIÇÃO É VÁLIDA
    if pos < 0 or pos > 8:
        print("Posição inválida!")
        continue

    linha, coluna = pos // 3, pos % 3

    # VERIFICA SE A POSIÇÃO ESTÁ OCUPADA
    if tabuleiro[linha][coluna] in ["X", "O"]:
        print("Posição ocupada!")
        continue

    tabuleiro[linha][coluna] = jogador_atual

    # VERIFICA VITÓRIA
    if verificar_vitoria(tabuleiro, jogador_atual):
        mostrar_tabuleiro(tabuleiro)
        print(f'JOGADOR {jogador_atual} VENCEU!')
        break

    # TROCA O JOGADOR
    if jogador_atual == "X":
        jogador_atual = "O"
    else:
        jogador_atual = "X"

else:
    mostrar_tabuleiro(tabuleiro)
    print("EMPATE! Ninguém venceu.")