def peak_booking_minutes(bookings):
    if len(bookings) < 2:
        return 0
    ordenados = sorted(bookings)
    overlap = 0
    cur_start, cur_end = ordenados[0]
    for start, end in ordenados[1:]:
        if start <= cur_end:
            if end > cur_end:
                overlap += cur_end - start
            else:
                overlap += end - start
    return overlap