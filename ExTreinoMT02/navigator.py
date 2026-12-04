def navigator(grid, destination):
    def move(cell):
        vizinhos = [(cell[0] - 1, cell[1]),
                    (cell[0] + 1, cell[1]),
                    (cell[0], cell[1] - 1),
                    (cell[0], cell[1] + 1)
                ]
        l = [c for c in vizinhos if (c[1] >= 0 and c[1] <= len(grid[0])) and (c[0] <= len(grid)-1 and c[0] >= 0) and grid[c[0]][c[1]] != "~"]
        return min(l, key = lambda c: (c[0] - destination[0])**2 + (c[1] - destination[1])**2)
    return move
