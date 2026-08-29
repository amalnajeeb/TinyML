
j = 1
n = 10
for i in range(n):
    for l in range(n-j):
        print(" ", end = "")
    if(i == (n-1)):
        print("<3"*(n))
        continue
    for k in range(j):


        if((k == 0) | (k == (j-1))):
            print("<3", end = "")
        else:
            print("  ", end = "")
    j = j + 1
    print("\r")
    

j = 4

print("\n")
for i in range(5):
    for l in range(5-j):
        print(" ", end = "")
    for k in range(j):
        print("<3", end = "")
    j = j - 1
    print("\r")
