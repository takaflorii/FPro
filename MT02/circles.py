import math
def common_points(c1, c2):
    raios = c1[2] + c2[2]
    d = math.sqrt((c1[0] - c2[0]) ** 2 + (c1[1] - c2[1]) ** 2)
    if d < raios:
        return 2
    elif d > raios:
        return 0
    else:
        return 1