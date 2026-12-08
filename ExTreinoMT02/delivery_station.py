def dist(x1, y1, x2, y2):
    return ((x1 - x2) ** 2 + (y1 - y2) ** 2) ** 0.5


def best_station(stations, restricted_zones):
    def nearest(pos):
        free = []
        for name, x, y in stations:
            blocked = any(
                dist(x, y, zone_x, zone_y) <= radius
                for zone_x, zone_y, radius in restricted_zones
            )
            if not blocked:
                free.append((name, x, y))

        if not free:
            return None

        return min(
            free,
            key=lambda station: (dist(pos[0], pos[1], station[1], station[2]), station[0]),
        )[0]

    return nearest

# Teste 1: Exemplo do enunciado ("Beta" dentro da zona restrita, "Alpha" mais perto que "Gamma")
st = [("Alpha", 0, 0), ("Beta", 2, 2), ("Gamma", 5, 0)]
zones = [(2, 2, 1.5)]
find = best_station(st, zones)
assert find((1, 1)) == "Alpha", "Erro no exemplo base"
assert find((4, 0)) == "Gamma", "Erro ao chamar nearest para outra posição"

# Teste 2: Fronteira da zona restrita (distância == radius NÃO é válida, tem de ser > radius)
st_borda = [("Borda", 3, 0), ("Fora", 5, 0)]
find_borda = best_station(st_borda, [(0, 0, 3)])
assert find_borda((3, 0)) == "Fora", "Erro: estação exatamente na borda da zona restrita deve ser excluída"

# Teste 3: Empate na distância (desempate por ordem alfabética do nome)
st_empate = [("Zeta", 0, 2), ("Alfa", 2, 0)]
find_empate = best_station(st_empate, [])
assert find_empate((0, 0)) == "Alfa", "Erro no desempate alfabético"

# Teste 4: Nenhuma estação válida ou lista de estações vazia -> None
assert best_station([("A", 1, 1)], [(1, 1, 5)])((0, 0)) is None, "Erro quando todas estão bloqueadas"
assert best_station([], [])((0, 0)) is None, "Erro com lista de estações vazia"

print("Todos os testes do Exercício 4 passaram! (20/20)")