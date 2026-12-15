def rotate_ccw(matrix, mult):
    n_linhas = len(matrix)
    n_colunas = len(matrix[0])
    if len(matrix) == 0:
        return []
    matriz_nova = []
    for l in range(n_linhas):
        linha_nova = []
        for c in range(n_colunas):
            linha_nova.append((matrix[l][c]) * mult)
        matriz_nova.append(linha_nova)
    return matriz_nova

m1 = [[1, 2, 3], [4, 5, 6]]
mult= 4

print(rotate_ccw(m1, mult))