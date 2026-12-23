# List of dictionaries

student_record = [{"name":"Ram", "roll_num":10, "marks":90},
                  {"name":"Sham", "roll_num":20, "marks":96}]

print(student_record)

for value in student_record:
    print(value)

# Append

student_record.append({"name":"Vilas", "roll_num":30, "marks":80})

# POP

student_record.pop()

print(student_record)