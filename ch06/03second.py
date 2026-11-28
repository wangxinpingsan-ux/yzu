fout=open("d:\\Users\\lucas\\Desktop\\yzu\\golf2.txt","w")
fin=open("d:\\Users\\lucas\\Desktop\\yzu\\golf.txt","r")
for index,i in enumerate(fin):
    i=i.strip()
    if index%2==0:
        print("name: ",file=fout,end="")
        print(i,file=fout)
    else:
        print("score: ",file=fout,end="")
        print(i,file=fout)
fout.close()
fin.close()