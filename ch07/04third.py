n=input("enter ")
n=n.split()
n=[int(i) for i in n ]
target=int(input('enter target '))
output=[]
for i in range(len(n)):
    for j in range(i+1, len(n)):
        if n[i] + n[j] == target:
            output.append(i)
            output.append(j)
print(output)