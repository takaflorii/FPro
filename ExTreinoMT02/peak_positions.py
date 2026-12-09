def peak_positions(grid):
    if not grid or not grid[0]:
        return []

    rows = len(grid)
    cols = len(grid[0])
    peaks = []

    for r in range(rows):
        for c in range(cols):
            vizinhos = []
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols:
                    vizinhos.append(grid[nr][nc])

            if grid[r][c] > max(vizinhos):
                peaks.append((r,c))
    return peaks