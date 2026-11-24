def comprehensions(i, j):
    nums = range(i, j+1)
    return(
        [x for x in nums if (x%10) in (3,8)],
        tuple(round(x**0.5, 2) for x in nums),
        {x: chr(x) for x in nums},
        {x%10 for x in nums}
        )