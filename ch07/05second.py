def factor(n):
    d=2
    a=[]
    while d<n:
        if n%d==0:
            a.append(d)
        d+=1
    return sorted(a,reverse=True)

n=int(input("enter "))
print(factor(n))