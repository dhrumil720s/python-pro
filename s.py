import math
a = float(input("Enter a value"))
b = float(input("Enter another Value "))
opp = str(input("Chosse an operator from (+,-,*,/,%)"))
def calculator(a , b, opp):
    if opp == "+":
     print("addition", a + b )
    elif opp == "-":
     print("Subtraction",a - b)
    elif opp == "*":
     print("multiplication",a * b)
    elif opp == "/":
     print("DIVISIOn",a/b)
    elif opp == "%":
     print("module",a%b)
    else:
     print("enter a valid operator")

calculator(a, b, opp)


    
