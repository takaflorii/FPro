def crowded_destinations(flights, min_passengers):
    resultado = {}
    for code, destination, passengers in flights:
        if destination not in resultado:
            resultado[destination] = set()
        if passengers >= min_passengers:
            resultado[destination].add(code)
    return resultado
