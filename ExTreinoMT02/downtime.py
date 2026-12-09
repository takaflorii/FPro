def total_downtime(intervals):
    if intervals == []:
        return 0
    ordenados = sorted(intervals)
    cur_start, cur_end = ordenados[0]
    total = 0
    for start, end in ordenados[1:]:
        if start <= cur_end:
            cur_end = max(cur_end, end)
        else:
            total += cur_end - cur_start
            cur_start, cur_end = start, end
    total += cur_end - cur_start
    return total