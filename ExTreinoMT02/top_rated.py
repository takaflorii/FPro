def top_rated_products(reviews, min_rating):
    final = {}
    for product, user, review in reviews:
        if product not in final:
            final[product] = []
        if review >= min_rating:
            final[product].append(user)
    return final

revs = [
    ("BookA", "u2", 5),
    ("BookA", "u1", 4),
    ("BookA", "u2", 5),
    ("BookB", "u3", 2),
    ("BookC", "u1", 3)
]