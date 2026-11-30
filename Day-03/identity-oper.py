# is operator identity
a = 5
b = 5
c = a is b
print(c)  # Output: True, because both a and b refer to the same object in memory

# is not operator identity
d = 10
e = 20
f = d is not e
print(f)  # Output: True, because d and e refer to different objects in memory
