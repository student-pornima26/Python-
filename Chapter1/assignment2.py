
#Question- Take diameter as input and calculate area of circle 
diameter =int(input("Enter diameter value:" ))
print(diameter)
r= diameter/2
print(r)
area = 3.14*r*r
print(area)


# diameter =input("Enter diameter value:" )
#  we get input input as string
# print(diameter)
#  if we divide it by integer value is not done because of string with integer divison
# r= diameter/2
# print(r)

# make input string value as int
diameter = int(input("Enter diameter value:" ))
print(diameter)
r= diameter/2
print(r)
area = 3.14 * (r ** 2)
              
print(area)