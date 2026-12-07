#two numbers

a=int(input("Enter first number: "))
b=int(input("Enter secong number: "))

if a>b:
    print(a, "is largest number")
else:
    print(b, "is largest number")




#three numbers

a=int(input("Enter first number: "))
b=int(input("Enter secong number: "))
c=int(input("Enter third number: "))

if a>b and a>c:
    print(a, "is largest number")
elif b>a and b>c:
    print(b, "is largest number")
else:
    print(c, "is largest number")
