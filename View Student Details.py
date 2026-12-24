def detailed_student_details():
    path = "students.json"
    try:
        with open(path, "r") as file:
            students = json.load(file)
