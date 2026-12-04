def rotate_ccw(matrix):
    n_linhas = len(matrix)
    n_colunas = len(matrix[0])
    if len(matrix) == 0:
        return []
    matriz_nova = []
    for c in range(n_colunas-1, -1, -1):
        coluna_nova = []
        for l in range(n_linhas):
            coluna_nova.append(matrix[l][c])
        matriz_nova.append(coluna_nova)
    return matriz_nova

m1 = [[1, 2, 3], [4, 5, 6]]

print(rotate_ccw(m1))