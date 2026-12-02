def find_highest_paid_employee(database):
    if database == ():
        return database
    else:
        highest_paid = (1, 1, 1, 1)
        for employee in database:
            if employee[3] > highest_paid[3]:
                highest_paid = employee
    return highest_paid

print(find_highest_paid_employee(((1, "Alice", "Engineering", 7500), )))
