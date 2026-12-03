def no_consecutives1(k):
    def helper(n):
        if n < 0:
            return 0
        bits = bin(n)
        if "11" not in bits:
            return 1 + helper(n - 1)
        return helper(n - 1)
    
    return helper(2**k - 1)