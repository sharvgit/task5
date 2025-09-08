"""exercise 1: Sum of Squares
Write a Python program that calculates and prints the sum of the squares of
numbers from 1 to 5 using a
for loop.
"""
# sum=0
# for i in range(1,6):
#     reslut=i**2
#     sum+=reslut
#     print(sum)
"""
    Exercise 2: Countdown
Write a Python program that uses a
while loop to print a countdown from 5 to 1."""

# count=5
# while count>=1:
#     print(count)
#     count-=1
    
"""3: Multiplication Table with Nested For Loop
Write a Python program to print the multiplication table for a user-specified
number using a nested for loop."""

# num_1=int(input("enter the number:"))
# for i in range(1,2):# only for the structure
#     for j in range(1,11):
#         print(f"{num_1} x{j}={num_1*j}")

"""Write a Python program that uses a "for" loop to find the sum of all even
numbers between 0 and 10 (inclusive)."""


# sum=0
# for i in range(0,11,2):
#     sum+=i
#     print(sum)

"""Calculate the sum of all numbers from 1 to a given number""" 
# sum=0 
# num_1=int(input("enter the number"))  
# for i in range(1,num_1):
#     sum+=i
#     print(sum)


"""Display numbers from a list using loop"""

# for i in [1,2,3,4,5,6,7,8,9]:
#     print(i)
    
"""    Display numbers from -10 to -1 using for loop"""
# for i in range(-10,0):
#     print(i)

"""Write a program to display all prime numbers within a range"""
first_num=int(input("enter first number in range:"))
last_num=int(input("enter the last number in range:"))
for num in range(first_num,last_num+1):
    if num>=1:
        for i in range(2,num):
            if num % i==0:
                break
        else:
            print(num)

        
              
