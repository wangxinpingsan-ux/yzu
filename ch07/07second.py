def fibonacci(n):
    a=[0,1]
    while a[-1]+a[-2]<= n:
        a.append(a[-1]+a[-2])
    return a
n=int(input("etner range "))
print(fibonacci(n))