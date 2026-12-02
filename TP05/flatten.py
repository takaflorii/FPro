def flatten(lst):
    lista = []
    for n in lst:
        if isinstance(n, int):
            lista.append(n)
        elif isinstance(n,list):
            for e in n:
                if isinstance(e, int):
                    lista.append(e)
    return lista

print(flatten([1, [2, 3], [4] , [5, 6], 7]))
