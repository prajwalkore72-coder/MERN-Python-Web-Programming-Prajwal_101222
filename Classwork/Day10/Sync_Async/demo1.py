import time

def get_message():
    time.sleep(3)
    return "Hello world"

print("Application started")

message = get_message()

print(message)

print("Application Completed")