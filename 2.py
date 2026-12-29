import math
def get_value():
    a =float (input("Enter Value of A \n"))
    b =float (input("Enter Value of B \n"))
    return a, b
def calculator(a, b):
    op = "+", "-", "*", "/";
    print("_________________________MENU_________________________")
    print("CHOOSE AN OPERATOR FROM: +,-,*,/")
    op = input("choose your opps gng")
    if op == "+":
        print(a + b)
    elif op == "-":
        print(a - b)
    elif op == "*":
        print(a * b)
    elif op == "/":
        print(a / b)
    else:
        print("Enter a VALID OPP GNG")




a, b = get_value()
calculator(a , b)
