grades = ["A", "A", "B", "A", "C", "B", "C", "F", "B", "B", "A", "A", "C", "C", "C"]
letter = input("Enter grade letter: ")
n_grades = len(grades)
l_grades = grades.count(letter)
percentage = l_grades / n_grades * 100
print(f"{percentage:.1f} %")

