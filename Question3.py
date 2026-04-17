"""
Write a program to create a function that accepts one string as input and checks whether it is Armstrong or not. Display the output neatly.
"""

def armstrong(inputted_str) :
    if not inputted_str.isdigit() :
        print("Enter a valid integer string!")
        return
    
    num = int(inputted_str)
    temp = num
    power = len(str(num))
    arm_sum = 0

    while temp > 0 :
        digit = temp % 10 
        arm_sum += digit ** power
        temp //= 10

    if arm_sum == num :
        print(f"{str} is armstrong")
    else :
        print(f"{str} is non-armstrong")

inputted_str = input("Enter a string : ")
armstrong(inputted_str)