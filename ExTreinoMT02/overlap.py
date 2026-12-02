def overlap_area(r1, r2):
    lsob_left = max(r1[0],r2[0])
    lsob_right = min(r1[0] + r1[2], r2[0] + r2[2])
    sob_x = lsob_right - lsob_left
    lsob_up = max(r1[1],r2[1])
    lsob_down = min(r1[1] + r1[3], r2[1] + r2[3])
    sob_y = lsob_up - lsob_down
    sobreposicao = sob_x * sob_y
    if sobreposicao > 0:
        return sobreposicao
    elif sobreposicao < 0:
        return (sobreposicao*(-1))
    else:
        return 0