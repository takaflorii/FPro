def diagonal_cells(board, cell, symbol):
    r, c = cell
    neighbours = [(r - 1, c - 1), (r - 1, c + 1), (r + 1, c - 1), (r + 1, c + 1)]
    return {(nr, nc) for nr, nc in neighbours if board[nr][nc] == symbol}