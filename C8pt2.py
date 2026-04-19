def setOrNot(number, n):
    if number&(1<<(n-1)):
        print("SET")
    else:
        print("NOT SET")
number = int(input("Enter any number:"))
n = int(input("Enter bit number: "))
setOrNot(number, n)