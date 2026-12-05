n = int(input("enter range "))
ans = [[1]]
for i in range(1, n):
    last = ans[-1]
    r = [1]
    for j in range(len(last)-1):
        r.append(last[j] + last[j+1])
    r.append(1)
    ans.append(r)

for i in ans:
    print(i)