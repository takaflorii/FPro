def count_paths(dirtree):
    pycount = 0
    ccount = 0
    for elmnt in dirtree:
        if isinstance(elmnt, (tuple, list)):
            count_paths(elmnt)
            py, c = count_paths(elmnt)
            pycount += py
            ccount += c
        elif isinstance(elmnt, str):
            if elmnt.endswith(".py"):
                pycount += 1
            elif elmnt.endswith(".c"):
                ccount += 1
    return (pycount, ccount)