try:
    a=int(input("Enter a number:"))
    while a%2==0:
        print("bye!")
except ValueError:
    print("invalid")