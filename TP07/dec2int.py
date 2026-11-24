from functools import reduce

def dec2int(alist):
    l = reduce(lambda atual, digito: atual * 10 + digito, alist)
    return l