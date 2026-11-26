def factor(n):
    a = []
    d = 2
    while d < n:
        if n % d == 0:
            a.append(d)
        d += 1
    return sorted(a)


n = int(input("enter "))
print(factor(n)[::-1])
