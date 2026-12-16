import os
from criando_matriz import *
from manipulando_matriz import *

LARANJA = "\033[38;5;208m"
VERDE = "\033[92m"
VERMELHO = "\033[91m"
AMARELO = "\033[93m"
BRANCO = "\033[97m"
CINZA = "\033[90m"
NEGRITO = "\033[1m"
RESET = "\033[0m"


def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")
    os.system("")  # Garante suporte a cores ANSI no console do Windows


def imprimir_cabecalho():
    largura = 58
    titulo = "CALCULADORA MATRICIAL COMPLETA".center(largura)
    print(f"{LARANJA}╔{'═' * (largura)}╗{RESET}")
    print(f"{LARANJA}║{NEGRITO}{BRANCO}{titulo}{RESET}{LARANJA}║{RESET}")
    print(f"{LARANJA}╚{'═' * (largura)}╝{RESET}")


def linha_secao(titulo):
    texto = f" {titulo} "
    restante = 58 - len(texto)
    esq = restante // 2
    dir_ = restante - esq
    return f"{LARANJA}├{'─' * esq}{NEGRITO}{BRANCO}{texto}{RESET}{LARANJA}{'─' * dir_}┤{RESET}"


def item_menu(num, desc):
    return (
        f"{LARANJA}│{RESET}  "
        f"{NEGRITO}{LARANJA}{num:<3}{RESET}"
        f"{CINZA}-{RESET} "
        f"{BRANCO}{desc:<49}{RESET}"
        f"{LARANJA}  │{RESET}"
    )


def imprimir_menu():
    print(f"\n{LARANJA}┌{'─' * 58}┐{RESET}")
    print(linha_secao("OPERAÇÕES INTERNAS"))
    print(item_menu("1", "Soma de todos os valores"))
    print(item_menu("2", "Subtração acumulada dos valores"))
    print(item_menu("3", "Média, maior e menor valor"))

    print(linha_secao("DIAGONAIS E REGIÕES"))
    print(item_menu("4", "Soma da diagonal principal (Traço)"))
    print(item_menu("5", "Soma da diagonal secundária"))
    print(item_menu("6", "Soma acima da diagonal principal"))
    print(item_menu("7", "Soma abaixo da diagonal principal"))
    print(item_menu("8", "Soma acima da diagonal secundária"))
    print(item_menu("9", "Soma abaixo da diagonal secundária"))
    print(item_menu("10", "Soma da área superior"))
    print(item_menu("11", "Soma da área inferior"))
    print(item_menu("12", "Soma da área direita"))
    print(item_menu("13", "Soma da área esquerda"))

    print(linha_secao("ÁLGEBRA E TRANSFORMAÇÕES"))
    print(item_menu("14", "Exibir matriz transposta (Aᵀ)"))
    print(item_menu("15", "Multiplicar matriz pela transposta (A × Aᵀ)"))
    print(item_menu("16", "Calcular determinante"))
    print(item_menu("17", "Verificar propriedades (Quadrada, Simétrica...)"))

    print(linha_secao("ESCALAR E DUAS MATRIZES (A e B)"))
    print(item_menu("18", "Operar matriz por um número (Escalar)"))
    print(item_menu("19", "Somar com outra matriz (A + B)"))
    print(item_menu("20", "Subtrair outra matriz (A - B)"))
    print(item_menu("21", "Multiplicar por outra matriz (A × B - Matricial)"))
    print(item_menu("22", "Multiplicar termo a termo (A * B)"))
    print(item_menu("23", "Dividir por outra matriz (A / B - Termo a termo)"))

    print(linha_secao("CONTROLE"))
    print(item_menu("24", "Digitar uma nova Matriz Principal (A)"))
    print(item_menu("0", "Sair"))
    print(f"{LARANJA}└{'─' * 58}┘{RESET}")


def mostrar_resultado(texto):
    eh_erro = "Erro" in texto or "ERRO" in texto or "inválida" in texto.lower()
    cor_texto = VERMELHO if eh_erro else VERDE
    cor_borda = VERMELHO if eh_erro else LARANJA
    rotulo = " ERRO " if eh_erro else " RESULTADO "

    print(f"\n{cor_borda}┌{rotulo}{'─' * (58 - len(rotulo))}┐{RESET}")
    for linha in texto.split("\n"):
        print(f"{cor_borda}│{RESET} {cor_texto}{linha}{RESET}")
    print(f"{cor_borda}└{'─' * 58}┘{RESET}")


def perguntar_substituicao(matriz_atual, nova_matriz):
    if nova_matriz is not None:
        resp = input("\nDeseja substituir a Matriz Principal (A) por esse resultado? (s/n): ").strip().lower()
        if resp == "s":
            return nova_matriz
    return matriz_atual


def main():
    limpar_tela()
    imprimir_cabecalho()
    matriz = criando_matriz("Matriz Principal (A)")

    while True:
        limpar_tela()
        imprimir_cabecalho()
        exibir_matriz(matriz, "Matriz Principal (A)")
        imprimir_menu()

        opcao = input("\nEscolha uma opção: ").strip()

        if opcao == "0":
            print(f"{AMARELO}\nEncerrando a calculadora. Até a próxima!{RESET}")
            break

        elif opcao == "24":
            matriz = criando_matriz("Nova Matriz Principal (A)")
            continue

        # Operações que retornam texto
        acoes_texto = {
            "1": soma_matriz,
            "2": subtracao_matriz,
            "3": media_e_extremos,
            "4": diagonal_principal,
            "5": diagonal_secundaria,
            "6": acima_dig_principal,
            "7": abaixo_dig_principal,
            "8": acima_dig_secundaria,
            "9": abaixo_dig_secundaria,
            "10": area_superior,
            "11": area_inferior,
            "12": area_direita,
            "13": area_esquerda,
            "16": calcular_determinante,
            "17": verificar_propriedades,
        }

        if opcao in acoes_texto:
            resultado = acoes_texto[opcao](matriz)
            mostrar_resultado(resultado)

        elif opcao == "14":
            nova = transposta(matriz, mostrar=True)
            matriz = perguntar_substituicao(matriz, nova)

        elif opcao == "15":
            nova = multiplicar_transposta(matriz)
            matriz = perguntar_substituicao(matriz, nova)

        elif opcao == "18":
            op = input("Digite a operação (+, -, *, /): ").strip()
            if op not in ("+", "-", "*", "/"):
                mostrar_resultado("Operação inválida! Use +, -, * ou /.")
            else:
                try:
                    num = float(input("Digite o número escalar: "))
                    if num.is_integer():
                        num = int(num)
                    nova = operacao_escalar(matriz, num, op)
                    matriz = perguntar_substituicao(matriz, nova)
                except ValueError:
                    mostrar_resultado("Erro: Digite um número válido.")

        elif opcao in ("19", "20", "21", "22", "23"):
            matriz_b = criando_matriz("Segunda Matriz (B)")
            exibir_matriz(matriz_b, "Segunda Matriz (B)")

            if opcao == "19":
                nova = somar_duas_matrizes(matriz, matriz_b)
            elif opcao == "20":
                nova = subtrair_duas_matrizes(matriz, matriz_b)
            elif opcao == "21":
                nova = multiplicar_duas_matrizes(matriz, matriz_b)
            elif opcao == "22":
                nova = multiplicar_elemento_a_elemento(matriz, matriz_b)
            elif opcao == "23":
                nova = dividir_duas_matrizes(matriz, matriz_b)

            matriz = perguntar_substituicao(matriz, nova)

        else:
            mostrar_resultado("Opção inválida! Escolha um número entre 0 e 24.")

        input("\nPressione ENTER para voltar ao menu...")


if __name__ == "__main__":
    main()