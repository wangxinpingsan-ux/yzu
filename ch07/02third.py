def matrix_add(a, b):
    y=[[0,0,0],[0,0,0],[0,0,0]]
    for i in range(3):
        for j in range(3):
            y[i][j]=int(a[i][j])+int(b[i][j])
    return y
a=[]
for i in range(3):
    n=input("enter three number ")
    n=n.split()
    a.append(n)
b=[]
for i in range(3):
    n=input("enter three number ")
    n=n.split()
    b.append(n)
for i in range(3):
    print(" ".join(map(str,matrix_add(a, b)[i])))
