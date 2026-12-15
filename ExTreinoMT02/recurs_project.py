def calcular_subtree(node):
    total = 0
    task, is_done, subtasks = node
    if is_done is True:
        total += 1
    for subtask in subtasks:
        total += calcular_subtree(subtask)
    return total

def count_done(root, target_task):
    task, is_done, subtasks = root
    if task == target_task:
        return calcular_subtree(root)
    for subtask in subtasks:
        res = count_done(subtask, target_task)
        if res != -1:
            return res

    return -1

proj = ("App", False, [
    ("Backend", True, [
        ("API", True, []),
        ("DB", False, [])
    ]),
    ("Frontend", False, [
        ("UI", True, [])
    ])
])

assert count_done(proj, "Backend") == 2, "Erro na subárvore Backend"
assert count_done(proj, "App") == 3, "Erro na raiz App"
assert count_done(proj, "DB") == 0, "Erro quando o total de concluídas é 0"
assert count_done(proj, "Deploy") == -1, "Erro quando target_task não existe"
print("Testes do Exercício A concluídos!")

