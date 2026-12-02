def chaser(maze, target):
    def step(cell):
        vizinhos = [(cell[0] - 1, cell[1]),
                    (cell[0] + 1, cell[1]),
                    (cell[0], cell[1] - 1),
                    (cell[0], cell[1] + 1)
                ]
        l = [c for c in vizinhos if maze[c[0]][c[1]] == " "]
        dist = (cell[0] - target[0])**2 + (cell[1] - target[1])**2
        return min(l,key=lambda c: (c[0] - target[0])**2 + (c[1] - target[1])**2)
    
    return step