def overlap_area(r1, r2):
    x1, y1, x2, y2= r1
    u1, v1, u2, v2 = r2
    overlap_x = max(0, min(x2, u2) - max(x1, u1))
    overlap_y = max(0, min(y2, v2) - max(y1, v1))
    return overlap_x * overlap_y