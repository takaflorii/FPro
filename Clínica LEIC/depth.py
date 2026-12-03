def depth(lst):
    maximo = 1
    for n in lst:
        if isinstance(n, list):
            maximo = max(maximo, 1 + depth(n))
    return maximo

print(depth([1, [2,[3]], 4]))
