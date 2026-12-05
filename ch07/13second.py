n=int(input("enter range "))
all=[[1]]
for i in range(n):
    a=[1]
    for j in range(len(all[-1])-1):
        a.append(all[-1][j]+all[-1][j+1])
    a.append(1)
    all.append(a)


for i in range(n):
    print(" " * ((n - i) * 2), end="")
    for x in all[i]:
        print(f"{x:4}", end="")
    print()