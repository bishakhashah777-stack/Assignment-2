"""
Create a program to design a dice guessing game with the following specifications: 
    I. The dice has values from 1 to 6. 
    II. The program should generate a random value for the dice roll. 
    III. The player should guess the dice value. 
    IV. If the guess is correct, show a smiling face. 
    V. If the guess is off by 1 (e.g., dice = 5, guess = 4), show a neutral face. 
"""

import random as rd

num = rd.randint(1, 6)
guess = 0

print()
print("You just entered into infinite loop\n",
      "Only correct will let you out of this loop \U0001F608")
print()
while True :
    guess = int(input("Enter your guess for roll dice : "))
    if guess == num :
        print("Bingo, \U0001F602")
        break
    elif abs(guess -num) == 1 :
        print("Near, \U0001F633")
    elif guess < num :
        print("Low call, \U0001f61E")
    else :
        print("Dice has only 1 to 6 numbers")