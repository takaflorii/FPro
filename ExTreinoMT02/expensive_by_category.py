def expensive_by_category(sales, min_price):
    resultado = {}
    for product, category, price in sales:
        if category not in resultado:
            resultado[category] = set()
        if price > min_price:
            resultado[category].add(product)
    return resultado