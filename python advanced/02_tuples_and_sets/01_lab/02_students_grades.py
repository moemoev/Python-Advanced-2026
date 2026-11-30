# n = int(input())
# students_grades = {}
#
# for _ in range(n):
#     student, grade = input().split(" ")
#     if student not in students_grades:
#         students_grades[student] = []
#
#     students_grades[student].append(float(grade))
#
# for k, v in students_grades.items():
#     print(f"{k} -> {' '.join([f'{el:.2f}' for el in v])} (avg: {(sum(v)/len(v)):.2f})")


n = int(input())
students_grades = {}

for _ in range(n):
    student, grade = input().split(" ")
    if student not in students_grades:
        students_grades[student] = []

    students_grades[student].append(grade)

for k, v in students_grades.items():
    print(f"{k} -> {' '.join(v)} (avg: {sum(float(el) for el in v)/len(v):.2f})")