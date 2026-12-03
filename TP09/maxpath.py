def max_path(tree):
    max = 0
    print(len(tree))
    for n in range(len(tree)):
        if isinstance(n, tuple):
            max = max_path(n[1:])
        else:
            max += n
        return max

print(max_path(((2, 1, ((1, 2, 2), 2, 1)), 0, (5, 4, 2))))