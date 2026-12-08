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

# Teste 1: Matriz retangular 2x3 -> 3x2 (exemplo do enunciado)
m1 = [[1, 2, 3], [4, 5, 6]]
assert rotate_cw(m1) == [[4, 1], [5, 2], [6, 3]], "Erro na matriz 2x3"
assert m1 == [[1, 2, 3], [4, 5, 6]], "Erro: a matriz original foi modificada!"

# Teste 2: Matriz retangular alta 3x2 -> 2x3
m2 = [[1, 2], [3, 4], [5, 6]]
assert rotate_cw(m2) == [[5, 3, 1], [6, 4, 2]], "Erro na matriz 3x2"

# Teste 3: Matriz quadrada 3x3 e 4 rotações seguidas voltam à original
m3 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
assert rotate_cw(m3) == [[7, 4, 1], [8, 5, 2], [9, 6, 3]], "Erro na matriz 3x3"
assert rotate_cw(rotate_cw(rotate_cw(rotate_cw(m3)))) == m3, "Erro: 4 rotações devem devolver a original"

# Teste 4: Matriz 1x1 e matriz vazia []
assert rotate_cw([[42]]) == [[42]], "Erro na matriz 1x1"
assert rotate_cw([]) == [], "Erro na matriz vazia"

print("Todos os testes do Exercício 2 passaram! (20/20)")