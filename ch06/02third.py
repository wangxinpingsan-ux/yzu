fout=open("C:\\yzu\\ch06\\golf.txt","w")
n=int(input("enter how many "))
for i in range(n):
    name=input("enter name ")
    print(name,file=fout)
    score=input("enter score ")
    print(score,file=fout)
fout.close()
 