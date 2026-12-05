import random
r=random.sample(range(1,6),4)
while True:
    a=0
    b=0
    n=input("enter ")
    n=n.split()
    n=[int(i) for i in n]
    for i in range(4) :
        if n[i] in r and n[i]!=r[i]:
            b+=1
        elif n[i]==r[i]:
            a+=1
        else:
            continue
    print(a,"A",b,"b")
    if a==4:
        break