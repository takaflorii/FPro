def remove_consecutive_duplicates(lst):
    new_list = []
    for n in range(len(lst)):
        if new_list == []:
            new_list.append(lst[n])
        elif lst[n-1] != lst[n]:
            new_list.append(lst[n])
        else:
            continue
    return new_list

print(remove_consecutive_duplicates([0, 0, 1, 2, 2, 1, 1]))