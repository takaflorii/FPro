def flat_neighbors_count(heights):
    if not heights or not heights[0]:
        return []
    linhas = len(heights)
    cols = len(heights[0])
    nova = []
    
    for r in range(linhas):
        linha_nova = []
        for c in range(cols):
            vizinhos = []
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < linhas and 0 <= nc < cols:
                    vizinhos.append(heights[nr][nc])
            linha_nova.append(vizinhos.count(heights[r][c]))
        nova.append(linha_nova)
    return nova

grid1 = [
    [5, 5, 2],
    [5, 1, 2]
]
print(flat_neighbors_count(grid1))