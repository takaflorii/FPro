def passing_students(students, passing_grade):
    return [
        s["name"]
        for s in students
        if (s["mt1"] + s["mt2"]) / 2 >= passing_grade
    ]