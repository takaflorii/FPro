import math


def tfidf(documents):
    docs_palavras = [doc.lower().split() for doc in documents]
    vocabulario = []
    for doc in docs_palavras:
        for palavra in doc:
            if palavra not in vocabulario:
                vocabulario.append(palavra)

    resultado = {}
    for palavra in vocabulario:
        resultado[palavra] = [doc.count(palavra) for doc in docs_palavras]

    N = len(documents)
    for palavra, contagens in resultado.items():
        n = sum(1 for c in contagens if c > 0)
        idf = math.log(N / n)
        resultado[palavra] = [round(c * idf, 3) for c in contagens]

    return resultado