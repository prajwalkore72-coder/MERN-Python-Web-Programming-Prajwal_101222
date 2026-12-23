# 1. Create a tuple containing student details
student = ("Rahul", 101, "10th", 89.5)

# 2. Print all elements of the tuple
print("Student Details (Tuple):", student)
print("Name:", student[0])
print("Roll Number:", student[1])
print("Standard:", student[2])
print("Marks:", student[3])

# 3. Attempt to modify one element and observe the result
try:
    student[3] = 95.0
except TypeError as e:
    print("Error encountered:", e)
    print("Observation: Tuples are immutable, so their elements cannot be modified.")