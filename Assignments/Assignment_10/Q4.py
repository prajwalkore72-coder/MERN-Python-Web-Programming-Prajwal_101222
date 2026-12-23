# 1. Create a dictionary to store student information
student = {
    "Name": "Priya",
    "Roll Number": 102,
    "Standard": "12th",
    "Marks": 88
}

# 2. Print all keys and values
print("Original Dictionary:")
for key, value in student.items():
    print(f"{key}: {value}")

# 3. Update the marks of the student
student["Marks"] = 94

# 4. Add a new key-value pair to the dictionary
student["Grade"] = "A"

print("\nUpdated Dictionary:")
print(student)