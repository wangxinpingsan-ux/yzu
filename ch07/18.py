import random
r=random.sample(range(1,10),4)
while True:
    a=0
    b=0
    n=input("enter four number ")
    n=n.split()
    n=[int(i) for i in n]
    for i in range(4):
        if n[i] in r and n[i]!=r[i]:
            b+=1
        elif n[i]==r[i]:
            a+=1
        else:
            continue
    if a==4:
        print(f"{a}A{b}B")
        break
    print(f"{a}A{b}B")


