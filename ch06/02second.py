fout=open("d:\\Users\\lucas\\Desktop\\yzu\\golf.txt","w")
n=int(input("how many "))
for i in range(2*n):
    if i%2==0:
        name=input("enter name ")
        print(name,file=fout)
    else:
        score=input("enter score ")
        print(score,file=fout)
fout.close()