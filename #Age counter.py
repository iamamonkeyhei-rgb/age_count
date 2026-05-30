#Age counter

try:
    age = int(input("Enter your age"))
    if age%2 == 0:
        print("Even number")
    else:
        print("Odd number")
except ValueError:
    print("Please type a number")