# Square '*' Pattern 
n = 5
for i in range(n):
    for j in range(n):
        print("*",end =" ")
    print()
print()

# Square '1' Pattern 
n = 5
for i in range(n):
    for j in range(n):
        print("1",end =" ")
    print()
print()

# Square Pattern 
n = 5
k = 1
for i in range(n):
    for j in range(n):
        print(k,end =" \t")
        k+=1
    print()
print()

n = 6
k = n**2 # or we can write 36 also if you know the n value orelse n**2 or n*n
for i in range(n):
    for j in range(n):
        print(k,end =" \t ")
        k-=1
    print()
print()

n= 5
for i in range(n):
    for j in range(n):
        print(i+1, end =" ")
    print()
print()

n=6
for i in range(n):
    for j in range(n):
        print(j+1, end =" ")
    print()
print()

n= 5
for i in range(n):
    for j in range(n):
        if (i+j)%2 == 0:
            print(0, end =" ")
        else:
            print(1,end = " ")
    print()
print()
                   #OR
n= 5
for i in range(n):
    for j in range(n):
        print((i+j)%2, end =" ")
    print()
print()