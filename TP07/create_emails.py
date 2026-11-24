def create_emails(names, domains):
    l = list(map(lambda p: p[0] + '@' + p[1], zip(names, domains)))
    return l
