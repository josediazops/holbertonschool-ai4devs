def average_score(students):
    """Return the average score of all students."""
    if not students:
        return 0
    total = 0
    for student in students:
        total += student.get("score", 0)
    return total / len(students)


def top_student(students):
    """Return the name of the student with the highest score."""
    if not students:
        return None
    best = students[0]
    for student in students:
        if student.get("score", 0) > best.get("score", 0):
            best = student
    return best["name"]


if __name__ == "__main__":
    class_a = [
        {"name": "Ana", "score": 90},
        {"name": "Luis", "score": 75},
        {"name": "Mia"},
    ]
    class_b = []
    print(average_score(class_a))
    print(average_score(class_b))
    print(top_student(class_b))
    assert average_score(class_a) == 55.0
    assert average_score(class_b) == 0
    assert top_student(class_a) == "Ana"
    assert top_student(class_b) is None
    print("All tests passed")
