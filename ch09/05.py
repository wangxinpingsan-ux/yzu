fin=open("C:\\Users\\wangx\\Downloads\\ch_09_dictionaries_and_sets (1)\\ch_09_Dictionaries_and_Sets\\10co2008CO_err.txt","r")
next(fin)
a={}
count={}
for i in fin:
    
    i=i.split()
    try:
        int(i[0].replace("/", ""))   
        int(i[1].replace(":", ""))
        b=float(i[2])
        if i[0] in a:
            count[i[0]]+=1
            a[i[0]]+=b
        else:
            count[i[0]]=1
            a[i[0]]=b

    except IndexError ,ValueError:
        continue

fin.close()
fout=open('C:\\yzu\\ch09\\avg.txt',"w")
print("Date         avg_close",file=fout)
for i in a:
    print(i,end=' ',file=fout)
    print(f"{a[i]/count[i]:.3f}",file=fout)