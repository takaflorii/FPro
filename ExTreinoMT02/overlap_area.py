def overlap_area(r1, r2):
    if r1[0] > r2[0]:
        if r1[2] > r2[0] and r1[3] > r2[1]:
            overlap_x = min(r1[2], r2[2]) - max(r1[0], r2[0]) 
            overlap_y = min(r1[3], r2[3]) - max(r1[1], r2[1]) 
            return overlap_x * overlap_y
        else:
                    return 0
    else:
        if r2[2] > r1[0] and r2[3] > r1[1]:
                    overlap_x = min(r1[2], r2[2]) - max(r1[0], r2[0]) 
                    overlap_y = min(r1[3], r2[3]) - max(r1[1], r2[1]) 
                    return overlap_x * overlap_y
        
        else:
            return 0
