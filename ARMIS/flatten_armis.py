def flatten(lst):
    nova_lista = []
    for elmnt in lst:
        if isinstance(elmnt,  int):
            nova_lista.append(elmnt)
        else:
            for n in elmnt:
                nova_lista.append(n)
    return nova_lista

print(flatten([1, [2, 3], [4], [5, 6], 7]))