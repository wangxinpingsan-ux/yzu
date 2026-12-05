up=0
right=0
while True:
    n=input("enter ").lower()
    if n=="#":
        break
    else:
        a=n.split()
    if a[0]=="up":
        up+=int(a[1])
    elif a[0]=="down":
        up-=int(a[1])
    elif a[0]=="right":
        right+=int(a[1])
    elif a[0]=="left":
        right-=int(a[1])

print((up**2+right**2)**0.5)