"""
Write  a  program  to  create  a  function  that  accepts two  integers and  displays  their sum,  difference, 
product, quotient values.
"""

def operation() :
    num1 = int(input("Enter a number : "))
    num2 = int(input("Enter a number : "))
    print("\n",
          f"{num1} + {num2} : {num1 + num2}\n",
          f"{num1} - {num2} : {num1 - num2}\n",
          f"{num1} * {num2} : {num1 * num2}\n",
          f"{num1} quotient to {num2} : {round((num1 / num2), 4)}\n")

operation()