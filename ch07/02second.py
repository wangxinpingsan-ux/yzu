def matrix_add(a, b):
    y=[[0,0,0],[0,0,0],[0,0,0]]
    for i in range(3):
        for j in range(3):
            y[i][j]=int(a[i][j])+int(b[i][j])
    return y
a=[]
for i in range(3):
    ai=input("enter three numbers ")
    ai=ai.split()
    a.append(ai)
b=[]
for i in range(3):
    bi=input("enter three numbers ")
    bi=bi.split()
    b.append(bi)

for i in matrix_add(a, b):
    print(" ".join(map(str,i)))