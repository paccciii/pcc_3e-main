# first_name = "ada"
# last_name = "lovelace"
# full_name = first_name + " " + last_name
# print("Hello, " + full_name.title() + "!")
# print(first_name.title())
# print(first_name.upper())
# seminar=set()
# print(type(seminar))

# def greet_user(name,age):
#     print("Display a simple greeting.")
#     print(f"Hello!  {name}, you are {age} years old." +f"{age}")
# greet_user("Bro", 25)

import time

def countdown(start, end):
    for i in range(end, start-1, -1):
        time.sleep(1)
        print(i)
    print("Countdown complete!")

countdown(0, 10)