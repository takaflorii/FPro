def passing(students):
    passed = list(id for id, grade in students if grade >= 9.5)
    return passed

print(passing([("up103", 7.4), ("up022", 14.5), ("up190", 10.5)]))
