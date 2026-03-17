# 1. Write a recursive function called countdown that takes a number n and prints numbers from n down to 1.
# 2. Write a recursive function called print_numbers that prints numbers from 1 to n.
# 3. Write a recursive function called factorial that calculates the factorial of a number.
# 4. Write a recursive function called sum_numbers that calculates the sum of numbers from 1 to n.
# 5. Write a recursive function called power that takes two numbers base and exponent and returns base raised to the power
# exponent.
# 6. Create a global variable called x with value 10.
# Write a function that prints the value of x inside the function.
# 7. Write a function where a variable y is created inside the function and printed.
# Explain what happens if you try to print y outside the function.
# 8. Write a program where a global variable and a local variable have the same name.
# Print both values to observe which one is used inside the function.
# 9. Write a recursive function called count_digits that returns the number of digits in a number.
# 10. Write a recursive function called recursive_sum_list that returns the sum of elements in a list.
# 11. Write a recursive function called reverse_number that reverses a number.
# 12. Write a recursive function called fibonacci that prints the nth Fibonacci number

# question1 

# def countdown(n):
#     if n==0:
#         print("done")
#         return
    
#     print(n)

#     return countdown(n-1)

# countdown(9)

# QUESTION 2 

# def countup(n,a):
#     if a==n:
#         print(n)
#         print("done")
#         return

#     print(a)
    
#     return countup(n,a+1)

# countup(9,1)

# QUESTION 3

# def fact(n):
    
#     if(n==1):
#         return 1
    
#     return  n*fact(n-1)

# print(fact(5))

#QUESTION 4

def sumcal(n,summ):
    if n<=1:
        return 1
    
    return summ+sumcal(n-1,summ)

total=sumcal(9,0)
print(total)