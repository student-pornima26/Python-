# methods in list

# indexing
# list are mutable
marks=[99, 100, 80, 95]
print(marks[1])
print("before change", marks)

# marks[1]=98
# print("after change", marks)

# Slicing
print(marks[1:3])
# it will print first and last value  

# list function
print(min(marks))
print(max(marks))
# it not work
# print(marks.append(83))

marks.append(83)
print(marks)

marks.sort()
print(marks)

marks.append(83)
print("append element", marks)
# print("append element"+ str(marks))

# it remove first occurence element 
marks.remove(83)
print("remove", marks)

marks.pop(4)
print("pop", marks)

# it first at which index number you want to insert and then element which you will inserted  
marks.insert(2,83)
print(marks)

# Strings are immutable
# name="Saumya"
# name[1] ="O"
# print(name)
