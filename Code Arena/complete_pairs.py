def complete_pairs (s1, s2):
    alfabeto = set("abcdefghijklmnopqrstuvwxyz")
    resultado = set()
    for w1 in s1:
        for w2 in s2:
            par = w1 + w2
            if alfabeto.issubset(set(par.lower())):
                resultado.add(par)
    return resultado