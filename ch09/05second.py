fin=open("D:\\Users\\lucas\\Downloads\\ch_09_dictionaries_and_sets\\ch_09_Dictionaries_and_Sets\\10co2008CO_err.txt","r")
next(fin)
a={}
count={}
for i in fin:
    i=i.split()
    try:
        int(i[0].replace("/", ""))      # Date
        int(i[1].replace(":", ""))      # Time
        b = float(i[2])                 # Close
    except ValueError,IndexError:
        continue

    if i[0] not in a:
        a[i[0]]=b
        count[i[0]]=1
    else:
        a[i[0]]+=b
        count[i[0]]+=1

fin.close()
for k,v in a.items():
    print(f"{k} {v/count[k]:.3f}")