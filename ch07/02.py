a=[]
b=[]
def matrix_add(a, b):
    x=[[0,0,0],[0,0,0],[0,0,0]]
    for i in range(3):
        for j in range(3):
            x[i][j]=int(a[i][j])+int(b[i][j])
    return x
for i in range(3):
    n=input("enter row1,2,3: ")
    n=n.split(",")
    a.append(n)
for i in range(3):
    n=input("enter row1,2,3: ")
    n=n.split(",")
    b.append(n)
for i in matrix_add(a, b):
    print(' '.join(map(str,(i))))


