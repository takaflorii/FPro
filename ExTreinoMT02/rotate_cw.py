def rotate_cw(matrix):
    nova_matriz = []
    if matrix != []: 
        colunas = len(matrix[0])
        linhas = len(matrix)
        for c in range(colunas):
            nova_linha = []
            for l in range(linhas-1, -1, -1):
                nova_linha.append(matrix[l][c])
            nova_matriz.append(nova_linha)
    return nova_matriz
