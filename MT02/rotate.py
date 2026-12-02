def rotate(matrix):
    num_colunas = len(matrix[0])
    num_linhas = len(matrix)
    nova_matriz = []
    for c in range(num_colunas):
        nova_linha = []
        for l in range(num_linhas-1, -1, -1):
            nova_linha.append(matrix[l][c])
        nova_matriz.append(nova_linha)

    return nova_matriz


