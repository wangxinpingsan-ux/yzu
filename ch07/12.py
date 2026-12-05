def transpose(a):
    
    a[0][1],a[1][0]=a[1][0],a[0][1]
    a[1][2],a[2][1]=a[2][1],a[1][2]
    a[0][2],a[2][0]=a[2][0],a[0][2]
    return a
a=[]
for i in range(3):
    i=input("enter ")
    i=i.split()
    a.append(i)
t=transpose(a)



for i in range(3):
    print(" ".join(t[i]))

