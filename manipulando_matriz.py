from criando_matriz import exibir_matriz


def eh_quadrada(matriz):
    return len(matriz) == len(matriz[0])


# ==========================================
# 1. OPERAÇÕES INTERNAS DA MATRIZ
# ==========================================

def soma_matriz(matriz):
    soma = sum(sum(linha) for linha in matriz)
    return f"Soma de todos os valores: {soma}"


def subtracao_matriz(matriz):
    sub = 0
    for linha in matriz:
        for valor in linha:
            sub -= valor
    return f"Subtração acumulada dos valores: {sub}"


def media_e_extremos(matriz):
    valores = [val for linha in matriz for val in linha]
    total = sum(valores)
    media = total / len(valores)
    maior = max(valores)
    menor = min(valores)
    return (
        f"Média dos elementos: {media:.2f}\n"
        f"Maior valor: {maior} | Menor valor: {menor}"
    )


# ==========================================
# 2. DIAGONAIS E ÁREAS (MATRIZES QUADRADAS)
# ==========================================

def diagonal_principal(matriz):
    if not eh_quadrada(matriz):
        return f"Erro: A diagonal principal exige uma matriz quadrada (atual: {len(matriz)}x{len(matriz[0])})."
    soma = sum(matriz[i][i] for i in range(len(matriz)))
    return f"Soma da diagonal principal (Traço): {soma}"


def diagonal_secundaria(matriz):
    if not eh_quadrada(matriz):
        return f"Erro: A diagonal secundária exige uma matriz quadrada (atual: {len(matriz)}x{len(matriz[0])})."
    n = len(matriz)
    soma = sum(matriz[i][n - 1 - i] for i in range(n))
    return f"Soma da diagonal secundária: {soma}"


def acima_dig_principal(matriz):
    if not eh_quadrada(matriz):
        return "Erro: Esta operação exige uma matriz quadrada."
    soma = sum(matriz[i][j] for i in range(len(matriz)) for j in range(len(matriz[0])) if j > i)
    return f"Soma acima da diagonal principal: {soma}"


def abaixo_dig_principal(matriz):
    if not eh_quadrada(matriz):
        return "Erro: Esta operação exige uma matriz quadrada."
    soma = sum(matriz[i][j] for i in range(len(matriz)) for j in range(len(matriz[0])) if j < i)
    return f"Soma abaixo da diagonal principal: {soma}"


def acima_dig_secundaria(matriz):
    if not eh_quadrada(matriz):
        return "Erro: Esta operação exige uma matriz quadrada."
    n = len(matriz)
    soma = sum(matriz[i][j] for i in range(n) for j in range(n) if i + j < n - 1)
    return f"Soma acima da diagonal secundária: {soma}"


def abaixo_dig_secundaria(matriz):
    if not eh_quadrada(matriz):
        return "Erro: Esta operação exige uma matriz quadrada."
    n = len(matriz)
    soma = sum(matriz[i][j] for i in range(n) for j in range(n) if i + j > n - 1)
    return f"Soma abaixo da diagonal secundária: {soma}"


def area_superior(matriz):
    if not eh_quadrada(matriz):
        return "Erro: Esta operação exige uma matriz quadrada."
    n = len(matriz)
    soma = sum(matriz[i][j] for i in range(n) for j in range(n) if i < j and i + j < n - 1)
    return f"Soma da área superior: {soma}"


def area_inferior(matriz):
    if not eh_quadrada(matriz):
        return "Erro: Esta operação exige uma matriz quadrada."
    n = len(matriz)
    soma = sum(matriz[i][j] for i in range(n) for j in range(n) if i > j and i + j > n - 1)
    return f"Soma da área inferior: {soma}"


def area_direita(matriz):
    if not eh_quadrada(matriz):
        return "Erro: Esta operação exige uma matriz quadrada."
    n = len(matriz)
    soma = sum(matriz[i][j] for i in range(n) for j in range(n) if i < j and i + j > n - 1)
    return f"Soma da área direita: {soma}"


def area_esquerda(matriz):
    if not eh_quadrada(matriz):
        return "Erro: Esta operação exige uma matriz quadrada."
    n = len(matriz)
    soma = sum(matriz[i][j] for i in range(n) for j in range(n) if i > j and i + j < n - 1)
    return f"Soma da área esquerda: {soma}"


# ==========================================
# 3. TRANSPOSTA, DETERMINANTE E PROPRIEDADES
# ==========================================

def transposta(matriz, mostrar=True):
    matriz_t = []
    for j in range(len(matriz[0])):
        linha = []
        for i in range(len(matriz)):
            linha.append(matriz[i][j])
        matriz_t.append(linha)

    if mostrar:
        exibir_matriz(matriz_t, "Matriz Transposta (Aᵀ)")
    return matriz_t


def multiplicar_transposta(matriz):
    matriz_r = transposta(matriz, mostrar=False)
    resultado = []

    for i in range(len(matriz)):
        linha = []
        for j in range(len(matriz_r[0])):
            soma = 0
            for k in range(len(matriz[i])):
                soma += matriz[i][k] * matriz_r[k][j]
            linha.append(soma)
        resultado.append(linha)

    exibir_matriz(resultado, "Resultado (A × Aᵀ)")
    return resultado


def calcular_determinante(matriz):
    if not eh_quadrada(matriz):
        return f"Erro: Determinante só existe para matrizes quadradas (atual: {len(matriz)}x{len(matriz[0])})."

    n = len(matriz)
    if n == 1:
        return f"Determinante (1x1): {matriz[0][0]}"
    if n == 2:
        det = matriz[0][0] * matriz[1][1] - matriz[0][1] * matriz[1][0]
        return f"Determinante (2x2): {det}"

    # Eliminação de Gauss para ordem >= 3
    m = [linha[:] for linha in matriz]
    det = 1
    for i in range(n):
        pivo = i
        while pivo < n and m[pivo][i] == 0:
            pivo += 1
        if pivo == n:
            return "Determinante: 0"
        if pivo != i:
            m[i], m[pivo] = m[pivo], m[i]
            det *= -1
        det *= m[i][i]
        for j in range(i + 1, n):
            fator = m[j][i] / m[i][i]
            for k in range(i, n):
                m[j][k] -= fator * m[i][k]

    if isinstance(det, float) and det.is_integer():
        det = int(det)
    else:
        det = round(det, 4)
    return f"Determinante ({n}x{n}): {det}"


def verificar_propriedades(matriz):
    linhas, colunas = len(matriz), len(matriz[0])
    props = []

    if linhas == colunas:
        props.append("• Quadrada: Sim")
        # Simétrica: A == A^T
        if matriz == transposta(matriz, mostrar=False):
            props.append("• Simétrica (A = Aᵀ): Sim")
        else:
            props.append("• Simétrica (A = Aᵀ): Não")

        # Identidade
        eh_identidade = True
        for i in range(linhas):
            for j in range(colunas):
                if (i == j and matriz[i][j] != 1) or (i != j and matriz[i][j] != 0):
                    eh_identidade = False
        props.append(f"• Matriz Identidade: {'Sim' if eh_identidade else 'Não'}")
    else:
        props.append(f"• Quadrada: Não ({linhas}x{colunas} - Retangular)")
        props.append("• Simétrica / Identidade: Não se aplica")

    eh_nula = all(val == 0 for linha in matriz for val in linha)
    props.append(f"• Matriz Nula: {'Sim' if eh_nula else 'Não'}")

    return "\n".join(props)


# ==========================================
# 4. OPERAÇÕES POR ESCALAR E ENTRE MATRIZES
# ==========================================

def operacao_escalar(matriz, escalar, operacao):
    resultado = []
    for linha in matriz:
        nova_linha = []
        for val in linha:
            if operacao == "*":
                res = val * escalar
            elif operacao == "/":
                if escalar == 0:
                    print("Erro: Não é possível dividir uma matriz por zero!")
                    return None
                res = val / escalar
            elif operacao == "+":
                res = val + escalar
            elif operacao == "-":
                res = val - escalar

            if isinstance(res, float) and res.is_integer():
                res = int(res)
            nova_linha.append(res)
        resultado.append(nova_linha)

    exibir_matriz(resultado, f"Matriz {operacao} {escalar}")
    return resultado


def somar_duas_matrizes(matriz_a, matriz_b):
    lin_a, col_a = len(matriz_a), len(matriz_a[0])
    lin_b, col_b = len(matriz_b), len(matriz_b[0])

    if lin_a != lin_b or col_a != col_b:
        print(f"\n[ERRO DE DIMENSÃO] Impossível somar: Matriz A é {lin_a}x{col_a} e Matriz B é {lin_b}x{col_b}.")
        print("Regra: Para somar duas matrizes, ambas devem ter exatamente o mesmo número de linhas e colunas.")
        return None

    resultado = [
        [matriz_a[i][j] + matriz_b[i][j] for j in range(col_a)]
        for i in range(lin_a)
    ]
    exibir_matriz(resultado, "Resultado (A + B)")
    return resultado


def subtrair_duas_matrizes(matriz_a, matriz_b):
    lin_a, col_a = len(matriz_a), len(matriz_a[0])
    lin_b, col_b = len(matriz_b), len(matriz_b[0])

    if lin_a != lin_b or col_a != col_b:
        print(f"\n[ERRO DE DIMENSÃO] Impossível subtrair: Matriz A é {lin_a}x{col_a} e Matriz B é {lin_b}x{col_b}.")
        print("Regra: Para subtrair duas matrizes, ambas devem ter exatamente o mesmo número de linhas e colunas.")
        return None

    resultado = [
        [matriz_a[i][j] - matriz_b[i][j] for j in range(col_a)]
        for i in range(lin_a)
    ]
    exibir_matriz(resultado, "Resultado (A - B)")
    return resultado


def multiplicar_duas_matrizes(matriz_a, matriz_b):
    lin_a, col_a = len(matriz_a), len(matriz_a[0])
    lin_b, col_b = len(matriz_b), len(matriz_b[0])

    if col_a != lin_b:
        print(f"\n[ERRO DE DIMENSÃO] Impossível multiplicar: Matriz A é {lin_a}x{col_a} e Matriz B é {lin_b}x{col_b}.")
        print(f"Regra: O número de colunas de A ({col_a}) deve ser igual ao número de linhas de B ({lin_b}).")
        return None

    resultado = []
    for i in range(lin_a):
        linha = []
        for j in range(col_b):
            soma = 0
            for k in range(col_a):
                soma += matriz_a[i][k] * matriz_b[k][j]
            if isinstance(soma, float) and soma.is_integer():
                soma = int(soma)
            linha.append(soma)
        resultado.append(linha)

    exibir_matriz(resultado, f"Resultado (A × B) [{lin_a}x{col_b}]")
    return resultado


def multiplicar_elemento_a_elemento(matriz_a, matriz_b):
    lin_a, col_a = len(matriz_a), len(matriz_a[0])
    lin_b, col_b = len(matriz_b), len(matriz_b[0])

    if lin_a != lin_b or col_a != col_b:
        print(f"\n[ERRO DE DIMENSÃO] Impossível multiplicar termo a termo: A ({lin_a}x{col_a}) != B ({lin_b}x{col_b}).")
        return None

    resultado = [
        [matriz_a[i][j] * matriz_b[i][j] for j in range(col_a)]
        for i in range(lin_a)
    ]
    exibir_matriz(resultado, "Multiplicação Elemento a Elemento")
    return resultado


def dividir_duas_matrizes(matriz_a, matriz_b):
    lin_a, col_a = len(matriz_a), len(matriz_a[0])
    lin_b, col_b = len(matriz_b), len(matriz_b[0])

    if lin_a != lin_b or col_a != col_b:
        print(f"\n[ERRO DE DIMENSÃO] Impossível dividir: Matriz A é {lin_a}x{col_a} e Matriz B é {lin_b}x{col_b}.")
        print("Regra: Na divisão elemento a elemento (A / B), ambas devem ter as mesmas dimensões.")
        return None

    resultado = []
    for i in range(lin_a):
        linha = []
        for j in range(col_a):
            if matriz_b[i][j] == 0:
                print(f"\n[ERRO MATEMÁTICO] Divisão por zero detectada na posição [{i}][{j}] da Matriz B!")
                return None
            val = matriz_a[i][j] / matriz_b[i][j]
            if val.is_integer():
                val = int(val)
            linha.append(val)
        resultado.append(linha)

    exibir_matriz(resultado, "Divisão Elemento a Elemento (A / B)")
    return resultado