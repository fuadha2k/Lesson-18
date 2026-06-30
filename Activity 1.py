try:
    a=int(input("Enter a number:"))
    print("The number entered is",a)
except ValueError as ex:
    print("exception",ex)