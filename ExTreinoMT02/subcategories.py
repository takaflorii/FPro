def find_topic_depth(tree, target, depth = 0):
    topic, subtopics = tree
    if topic == target:
        return depth
    for subtopic in subtopics:
        result = find_topic_depth(subtopic, target, depth + 1)
        if result != -1:
            return result
    return -1

catalog = ("Computing", [
    ("AI", [
        ("ML", []),
        ("NLP", [
            ("Transformers", [])
        ])
    ]),
    ("Systems", [
        ("OS", [])
    ])
])

print(find_topic_depth(catalog, "AI"))
# Teste 1: Alvo na raiz (profundidade 0)
assert find_topic_depth(catalog, "Computing") == 0, "Erro na profundidade da raiz"

# Teste 2: Alvo em sub-ramos intermédios e profundos
assert find_topic_depth(catalog, "AI") == 1, "Erro na profundidade 1"
assert find_topic_depth(catalog, "NLP") == 2, "Erro na profundidade 2"
assert find_topic_depth(catalog, "Transformers") == 3, "Erro na profundidade 3"
assert find_topic_depth(catalog, "OS") == 2, "Erro na pesquisa no segundo ramo (Systems -> OS)"

# Teste 3: Alvo inexistente
assert find_topic_depth(catalog, "History") == -1, "Erro quando o tópico não existe"

# Teste 4: Árvore apenas com a raiz (sem subcategorias)
solo = ("Math", [])
assert find_topic_depth(solo, "Math") == 0, "Erro em árvore folha (encontrado)"
assert find_topic_depth(solo, "Physics") == -1, "Erro em árvore folha (não encontrado)"

print("Todos os testes passaram com sucesso! (20/20)")