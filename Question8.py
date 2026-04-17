"""
Write  a program to  accept a list  of  numbers  from the user  and return a new  list with all  duplicates 
removed and the numbers sorted in ascending order
"""

num = []
n = int(input("Number of entry for list : "))

for i in range(n) :
    li_num = int(input("Enter numbers in list : "))
    num.append(li_num)

unique = []

for n in num :
    if n not in unique :
        unique.append(n)

unique.sort()

print(f"Sorted list with no duplicate value : {unique}")