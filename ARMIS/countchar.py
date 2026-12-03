def countCharR(s, ch):
    if s == "":
        return 0
    if s[0] == ch:
        return 1 + countCharR(s[1:], ch)
    else:
        return countCharR(s[1:], ch)

print(countCharR("banana", "a"))