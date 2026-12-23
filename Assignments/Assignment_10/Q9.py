# 1. Create a dictionary where the key is a subject name and the value is a list of marks
subject_marks = {
    "Math": [85, 90, 88],
    "Science": [78, 82, 80],
    "English": [92, 89, 95]
}

# 2. Print each subject along with its marks using a loop
print("Subject-wise Marks:")
for subject, marks in subject_marks.items():
    print(f"{subject}: {marks}")