def adjust_grades(students, f):
    return [(name, f(grade)) for name, grade in students]