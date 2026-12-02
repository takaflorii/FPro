def time_diff(time1, time2):
    tot1 = time1[0] * 60 + time1[1]
    tot2 = time2[0] * 60 + time2[1]
    diferenca = abs(tot2-tot1)
    result = (diferenca // 60, diferenca%60)
    return result

print(time_diff((14,30),(17, 45)))