def subtree_size(node):
    _, size, children = node
    if children is None:
        return size
    total = 0
    for child in children:
        total += subtree_size(child)
    return total


def folder_size(root, target_folder):
    name, _, children = root
    if children is None:
        return -1
    if name == target_folder:
        return subtree_size(root)
    for child in children:
        res = folder_size(child, target_folder)
        if res != -1:
            return res
    return -1