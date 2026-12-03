def gcd_rec(a, b):
    if b == 0:
        gcd = a
    elif a == b:
        gcd = 1
    else:
        r = a % b
        a = b
        b = r
        gcd = gcd_rec(a,b)
    return gcd