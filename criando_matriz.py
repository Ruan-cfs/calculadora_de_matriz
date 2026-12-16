LARANJA = "\033[38;5;208m"
BRANCO = "\033[97m"
CINZA = "\033[90m"
NEGRITO = "\033[1m"
RESET = "\033[0m"

def criando_matriz(nome="Matriz"):
    print(f"\n--- Configurando {nome} ---")
    while True:
        try:
            linhas = int(input("Digite a quantidade de linhas: "))
            colunas = int(input("Digite a quantidade de colunas: "))
            if linhas > 0 and colunas > 0:
                break
            print("A matriz deve ter pelo menos 1 linha e 1 coluna.")
        except ValueError:
            print("Entrada inválida! Digite apenas números inteiros.")

    matriz = []
    for i in range(linhas):
        linha = []
        for j in range(colunas):
            while True:
                try:
                    num = float(input(f"  Valor [{i}][{j}]: "))
                    # Se for inteiro exato (ex: 5.0), guarda como int para ficar mais limpo
                    if num.is_integer():
                        num = int(num)
                    linha.append(num)
                    break
                except ValueError:
                    print("  Digite um número válido!")
        matriz.append(linha)

    return matriz

def exibir_matriz(matriz, titulo="Matriz"):
    if not matriz:
        print(f"\n{CINZA}[{titulo} vazia]{RESET}")
        return

    linhas = len(matriz)
    colunas = len(matriz[0])
    cabecalho = f" {titulo} ({linhas}x{colunas}) "

    # Calcula largura apenas em cima do texto visível (sem códigos de cor)
    largura = 4
    for linha in matriz:
        for val in linha:
            texto = f"{val:.2f}" if isinstance(val, float) else str(val)
            if len(texto) + 2 > largura:
                largura = len(texto) + 2

    # Largura total interna da linha da matriz
    largura_linha = colunas * (largura + 2) - 1
    tamanho_borda = max(len(cabecalho), largura_linha)

    print(f"\n{LARANJA}┌{cabecalho.ljust(tamanho_borda, '─')}┐{RESET}")

    for linha in matriz:
        partes = []
        for val in linha:
            if isinstance(val, float):
                celula = f"{val:>{largura}.2f}"
            else:
                celula = f"{val:>{largura}}"
            partes.append(f"{BRANCO}{celula}{RESET}")
        miolo = f" {LARANJA}│{RESET} ".join(partes)
        print(f"{LARANJA}│{RESET} {miolo} {LARANJA}│{RESET}")

    print(f"{LARANJA}└{'─' * tamanho_borda}┘{RESET}")