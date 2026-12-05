def transpose(a):
    a[0][1],a[1][0]=a[1][0],a[0][1]
    a[0][2],a[2][0]=a[2][0],a[0][2]
    a[1][2],a[2][1]=a[2][1],a[1][2]
    return a
a=[]
for i in range(3):
    i=input("enter threee numbers ")
    i=i.split()
    a.append(i)
b=transpose(a)
for i in b:
    print(" ".join(i))