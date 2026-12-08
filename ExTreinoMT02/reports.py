def subtree_max(node):
    _, salary, reports = node
    best = salary
    for report in reports:
        best = max(best, subtree_max(report))
    return best


def max_team_salary(node, target_manager):
    name, salary, reports = node
    if name == target_manager:
        return subtree_max(node)
    for report in reports:
        result = max_team_salary(report, target_manager)
        if result != -1:
            return result
    return -1

org = ("CEO", 10000, [
    ("VP_Eng", 7000, [
        ("TechLead", 8500, []),
        ("Dev", 4000, [])
    ]),
    ("VP_Sales", 6500, [])
])

# Teste 1: Subárvore intermédia onde um subordinado ganha mais que o gestor
assert max_team_salary(org, "VP_Eng") == 8500, "Erro na subárvore VP_Eng"

# Teste 2: Raiz da árvore inteira ("CEO")
assert max_team_salary(org, "CEO") == 10000, "Erro na raiz CEO"

# Teste 3: Nó folha (sem subordinados diretos)
assert max_team_salary(org, "Dev") == 4000, "Erro no nó folha Dev"
assert max_team_salary(org, "VP_Sales") == 6500, "Erro no nó folha VP_Sales"

# Teste 4: Gestor inexistente na hierarquia -> -1
assert max_team_salary(org, "Intern") == -1, "Erro quando target_manager não existe"

# Teste 5: Árvore com apenas um elemento (sem subordinados)
solo = ("Founder", 5000, [])
assert max_team_salary(solo, "Founder") == 5000, "Erro em árvore de 1 só nó (encontrado)"
assert max_team_salary(solo, "Ghost") == -1, "Erro em árvore de 1 só nó (não encontrado)"

print("Todos os testes do Exercício 5 passaram! (20/20)")