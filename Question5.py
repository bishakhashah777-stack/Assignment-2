"""
Write  a  function  that  accepts  a  list  of  student  names  and  returns  the  names  sorted  in reverse 
alphabetical order.
"""
def std_reverse_alphabetical() :
    std = list()
    n = int(input("Number of student you wish to enter : "))

    for i in range(1, n +1 ) :
        std_name = input("Enter student name : ")
        std.append(std_name)

    std.sort(reverse = True)
    print(std)

std_reverse_alphabetical()