def union_with(combine, dict1, dict2):
    return {
        k: combine(dict1[k], dict2[k]) if (k in dict1 and k in dict2)
        else (dict1[k] if k in dict1 else dict2[k])
        for k in dict1.keys() | dict2.keys()
    }