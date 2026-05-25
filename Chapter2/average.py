# avg of two number
a= int(input("Enter first number:"))
print(a)
b= int(input("Enter second number: "))
print(b)
c=int(input("Enter third number: "))
#avg=a+b+c/2
# in this code we get error due to operator precedance it first divide and then add it behave like a c/2 which mean if a=4 b=6 c=4 then 4/2=2 4+6+2=12 it gives you 12 

# in this code it first calculate bracket value anfd then divide
avg=(a+b+c)/2
print("average of a,b and c is : ", avg)
