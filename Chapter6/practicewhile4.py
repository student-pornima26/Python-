# WAP to print this pattern
"""
*
* *
* * *
* * * *
* * * * *
"""

i=5

while (i>=1):
    print("*" * i)
    i=i-1

print("We are out of while loop with printing descending value and i value should be 0", i)

# here i value is 0 for next value it is zero value

while (i<=5):
    print("*" * i)
    i=i+1
print("We are out of while loop with printing ascending value and i value should be 6", i)