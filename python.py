#Print name using recursion
def print_name(name, n):
    if n == 0:  
        return

    print(name)
    print_name(name, n - 1)
print_name("Anas", 5)

#when name>5 the base condition is met so the function stops calling itself. and returns all the values.

#print linearly using recursion from 1 to N
def print_1_to_n(n):
   
    if n == 0:
        return

    print_1_to_n(n - 1)   
    print(n)              


print_1_to_n(5)

#we printed the linear number from one to n using the same logic from recrusion but here we called the function before printing the number so it printed in increasing order.
