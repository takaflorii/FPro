def dist(x1, y1, x2, y2):
    return ((x1 - x2) ** 2 + (y1 - y2) ** 2) ** 0.5


def strongest_beacon(beacons, hazards):
    def connect(pos):
        available = [
            (name, x, y, strength)
            for name, x, y, strength in beacons
            if all(dist(x, y, hx, hy) > r for hx, hy, r in hazards)
            and dist(x, y, pos[0], pos[1]) <= 10.0
        ]
        if not available:
            return None
        
        return min(available, key=lambda b: (-b[3], b[0]))[0]
    return connect


# Teste 1: Exemplo do enunciado (zona de perigo, fora de alcance e empate por nome)
b = [("B1", 0, 0, 80), ("B2", 2, 2, 95), ("B3", 4, 0, 80), ("B4", 20, 0, 100)]
hz = [(2, 2, 1.0)]
link = strongest_beacon(b, hz)
assert link((1, 0)) == "B1", "Erro no exemplo base"

# Teste 2: Distância exatamente igual a 10.0 (VÁLIDA, <= 10.0) vs exatamente na borda do hazard (INVÁLIDA, == radius)
b2 = [("BordaHazard", 3, 0, 99), ("LimiteAlcance", 10, 0, 50)]
link2 = strongest_beacon(b2, [(0, 0, 3)])
assert link2((0, 0)) == "LimiteAlcance", "Erro nas fronteiras de hazard/alcance"

# Teste 3: Sinal maior vence mesmo estando mais longe (desde que <= 10.0)
b3 = [("FracoPerto", 1, 0, 40), ("ForteLonge", 8, 0, 90)]
assert strongest_beacon(b3, [])((0, 0)) == "ForteLonge", "Erro: deve escolher o sinal mais forte, não o mais perto"

# Teste 4: Nenhum beacon válido ou dentro de alcance -> None
assert strongest_beacon(b, hz)((100, 100)) is None, "Erro quando todos estão fora de alcance"
assert strongest_beacon([], [])((0, 0)) is None, "Erro com lista vazia"

print("Testes públicos do Exercício 4 concluídos!")
