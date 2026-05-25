myTuple=(87, 64, 33)
studentTuple=("khushi", "divya", "ishaan","divya")

# tuple are not changeable/immutable
# studentTuple[1]="achal"

# forindexing use square bracket
print(studentTuple[2])

# empty tuple
emptyTuple= ()
# both are tuple type
print(type(emptyTuple))
print(type(studentTuple))

singleTuple =(1)
print(type(singleTuple))
# it is print int value 

singleTuple = (2.1)
print(type(singleTuple))

# it prints index value 
print(studentTuple.index("divya"))

# it print number of element in tuple
print(studentTuple.count("divya"))
# print(studentTuple.index("aditya"))

print(len(myTuple))


marks=(77 ,98 ,54)
print(max(marks))
print(min(marks))