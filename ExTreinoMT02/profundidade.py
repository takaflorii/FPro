def calcular_node(node):
    depth = 0
    name, subcategories = node
    for category in subcategories:
        depth = max(depth, 1+calcular_node(category))
    return depth

def category_depth(root, target_category):
    name, subcategories = root
    if name == target_category:
        return calcular_node(root)
    for category in subcategories:
        res = category_depth(category, target_category)
        if res != -1:
            return res

    return -1

counts = {}
for w in ["hi", "yo", "hi"]:
    counts[w] = counts.get(w, 0) + 1
print(counts)