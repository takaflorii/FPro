def flatten(alist):
    nova_lista = []
    for n in range(len(alist)):
        if isinstance(alist[n], list):
            nova_lista.extend(flatten(alist[n]))
        else:
            nova_lista.append(alist[n])
    return nova_lista
