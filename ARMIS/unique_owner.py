def unique_owner(cars):
    unico_dono = []
    for m, items in cars.items():
        p, o, a, y = items
        if len(o) == 1:
            unico_dono.append(o)
    return unico_dono
