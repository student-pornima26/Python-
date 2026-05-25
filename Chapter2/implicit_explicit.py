# implicit conversion (automatic)
x=5 #int
y=10.5 #float
z= x+y # automatic convert z as float for answer the question it have to amke it as float
print("Answer is", z)
print("Datatype of z is:", type(z))

# Explicit conversion (manual)

# take num as input, convert to float and print both original and converted value
num1=input("Enter a num:")
converted_value=float(num1)
print("Original value is:", num1, "Data type:", type(num1))
print("Converted value is:", converted_value, "Data type:", type(converted_value))
