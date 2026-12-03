def maximum_recursive(lst):
    if type(lst) is list:
        assert len(lst) > 0, "Expected a non-empty list."
        if len(lst) == 1:
            maximo = lst[0]
        elif lst[0] > maximum_recursive(lst[1:]):
            maximo = lst[0]
        else:
            maximo = maximum_recursive(lst[1:])
        return maximo
