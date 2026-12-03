def max_path(tree):
    if tree == ():
        return 0
    if isinstance(tree, int):
        return tree
    
    esq, val, dir = tree
    return val + max(max_path(esq), max_path(dir))