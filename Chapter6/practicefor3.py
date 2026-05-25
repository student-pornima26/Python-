# multiplaction table of any number by user defined

num=int(input("Enter a number:"))
mul=0

for i in range(1,11,1):
    mul=num*i
    print(f"{num} * {i} = {mul}")

# print 100 to 1

for j in range(100,0,-1):
    print(j)

n=(input("Enter your name:"))
for name in range(1,6,1):
    print(n.upper())