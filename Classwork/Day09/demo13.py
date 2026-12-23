# set

s1 = {11, 22, 33, 44}

print(s1)

for value in s1:
    print(value)

# Add

s1.add(55)

# POP

s1.pop()

# Remove

s1.remove(44)

print(s1)


# Duplicate remove 

s2 = {20, 30, 40, 50}

s3 = {50, 60, 70, 80}

print(f"Union = {s2.union(s3)}")

print(f"Intersection = {s2.intersection(s3)}")