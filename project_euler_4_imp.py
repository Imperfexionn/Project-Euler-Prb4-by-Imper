# Basically Project Euler Problem #4 Solved by Imper.
# ------------------------------------------------ #
# Task: Find the largest palindrome made from the product of two -digit numbers.

a=0
b=0
max_palin=0
for a in range(100,1000):
    for b in range(100, 1000):
        prod=a*b
        if str(prod) == str(prod)[::-1] and prod > max_palin:
            max_palin=0
            max_palin=prod
print(max_palin)
