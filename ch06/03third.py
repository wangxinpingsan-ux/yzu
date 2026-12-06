fin=open("C:\\yzu\\ch06\\golf.txt","r")
fout=open("C:\\yzu\\ch06\\golf2.txt",'w')
for i,k in enumerate(fin):
    k=k.strip()
    if i%2==0:
        print("Name: ",end="",file=fout)
        print(k,file=fout)
    else:
        print("Score:",end="",file=fout)
        print(k,file=fout)
fin.close()
fout.close()
