n=input("enter ")
num=[int(i) for i in n.split()]
target=int(input("enter target "))
for index,i in enumerate(num):
    for ind,j in enumerate(num):
        if i+j==target:
            if index==ind:
                continue
            elif index>ind:
                continue
            else:
                print(index,ind)
