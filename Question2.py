"""
Write  a  program  to  implement  separate  functions  for  the  following  mathematical  operations.  Each 
function should take two user inputs as parameters, operate, and return the result. Display the results 
clearly with proper formatting.
    I. Addition 
    II. Multiplication 
    III. Division 
    IV. Floor Division 
    V. Exponentiation
"""

def addition(num1, num2) :
    return num1 + num2

def multiplication(num1, num2) :
    return num1 * num2

def division(num1, num2) :
    return round(num1 / num2 , 3)

def floor_division(num1, num2) :
    return num1 // num2

def exponential(num, exp) :
    return num ** exp

print("Enter number for\n",
      "addition\n",
      "multiplication\n",
      "division\n",
      "floor division\n")

num1 = int(input("Enter num1 : "))
num2 = int(input("Enter num2 : "))

print()
print("Enter number and exponential\n")

num = int(input("Enter a number : "))
exp = int(input("Enter an exponential number : "))

print(f"{num1} + {num2} : {addition(num1, num2)}")
print(f"{num1} * {num2} : {multiplication(num1, num2)}")
print(f"{num1} / {num2} : {division(num1, num2)}")
print(f"{num1} // {num2} : {floor_division(num1, num2)}")
print(f"{num} ** {exp} : {exponential(num, exp)}")