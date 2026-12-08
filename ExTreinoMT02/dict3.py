def late_borrowers(loans, min_days):
    late = {}
    for user, book, days in loans:
        if user not in late:
            late[user] = []
        if days >= min_days:
            if book not in late[user]:
                late[user].append(book)
                late[user].sort()
    return late

# Teste 1: Exemplo do enunciado (inclui duplicados e utilizador sem atrasos >= min_days)
logs = [
    ("ana", "ISBN-2", 5),
    ("rui", "ISBN-1", 0),
    ("ana", "ISBN-1", 3),
    ("ana", "ISBN-2", 7),
    ("rui", "ISBN-3", 2)
]
print(late_borrowers(logs, 3))
assert late_borrowers(logs, 3) == {"ana": ["ISBN-1", "ISBN-2"], "rui": []}, "Erro no exemplo base"

# Teste 2: Fronteira exata (days_late == min_days deve ser incluído)
logs_fronteira = [
    ("joao", "ISBN-9", 4),
    ("joao", "ISBN-1", 4),
    ("maria", "ISBN-5", 3)
]
assert late_borrowers(logs_fronteira, 4) == {"joao": ["ISBN-1", "ISBN-9"], "maria": []}, "Erro na fronteira days_late == min_days"

# Teste 3: Todos os utilizadores sem livros em atraso suficiente
assert late_borrowers([("carlos", "ISBN-1", 1), ("sara", "ISBN-2", 0)], 5) == {"carlos": [], "sara": []}, "Erro quando ninguém atinge min_days"

# Teste 4: Lista de empréstimos vazia
assert late_borrowers([], 3) == {}, "Erro com lista vazia"

print("Todos os testes do Exercício 3 passaram! (20/20)")