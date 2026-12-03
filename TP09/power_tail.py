def power_tail(base, exp, acc):
    if exp == 0:
        return acc
    return power_tail(base, exp - 1, acc * base)


def power(base, exp):
    return power_tail(base, exp, 1)