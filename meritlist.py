# Merit List Program using Selection Sort and Insertion Sort

# Accept number of students
n = int(input("Enter number of students: "))

students = []

# Accept student details
for i in range(n):
    print(f"\nEnter details of Student {i+1}")
    name = input("Name: ")
    cgpa = float(input("CGPA: "))
    students.append([name, cgpa])

# -----------------------------
# (A) Selection Sort (Descending)
# -----------------------------
selection_students = [s[:] for s in students]

for i in range(n):
    max_index = i
    for j in range(i + 1, n):
        if selection_students[j][1] > selection_students[max_index][1]:
            max_index = j

    selection_students[i], selection_students[max_index] = (
        selection_students[max_index],
        selection_students[i],
    )

print("\nMerit List using Selection Sort (Descending CGPA):")
print("--------------------------------------")
for i, s in enumerate(selection_students, start=1):
    print(f"{i}. {s[0]} - CGPA: {s[1]}")

# -----------------------------
# (B) Insertion Sort (Descending)
# -----------------------------
insertion_students = [s[:] for s in students]
shift_count = 0

for i in range(1, n):
    key = insertion_students[i]
    j = i - 1

    while j >= 0 and insertion_students[j][1] < key[1]:
        insertion_students[j + 1] = insertion_students[j]
        shift_count += 1
        j -= 1

    insertion_students[j + 1] = key

print("\nMerit List using Insertion Sort (Descending CGPA):")
print("--------------------------------------")
for i, s in enumerate(insertion_students, start=1):
    print(f"{i}. {s[0]} - CGPA: {s[1]}")

print("\nTotal Number of Shifts:", shift_count)

# -----------------------------
# (C) Display Top 1 Student
# -----------------------------
print("\nTop 1 Student")
print("--------------------------------------")
print("Name :", selection_students[0][0])
print("CGPA :", selection_students[0][1])