def impares(lista):
    n_impares = 0
    lista = list(lista)
    for n in lista:
        if n%2 == 1:
            n_impares += 1
            lista[n] = 0

    return (n_impares)

print(impares((1,3,4,7)))
