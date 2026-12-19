def average_score(students):
    """Return the average score of all students."""
    total = 0
    for student in students:
        total += student["score"]
    return total / len(students)


def top_student(students):
    """Return the name of the student with the highest score."""
    best = students[0]
    for student in students:
        if student["score"] > best["score"]:
            best = student
    return best["name"]


if __name__ == "__main__":
    class_a = [
        {"name": "Ana", "score": 90},
        {"name": "Luis", "score": 75},
        {"name": "Mia"},  # score missing
    ]
    class_b = []
    print(average_score(class_a))  # KeyError: 'score'
    print(average_score(class_b))  # ZeroDivisionError
    print(top_student(class_b))    # IndexError
