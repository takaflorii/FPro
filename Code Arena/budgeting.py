def budgeting(budget, products, wishlist):
    new_list = wishlist.copy()
    custo = 0
    for name, qtd in wishlist.items():
        custo += products[name] * qtd
    if budget >= custo:
        return new_list
    else:
        ordenados = sorted(new_list.keys(), key=lambda name: products[name])
        for name in ordenados:
            while new_list[name] > 0 and custo > budget:
                new_list[name] -= 1
                custo -= products[name]
            if new_list[name] == 0:
                del new_list[name]
        
    return new_list 
