fin=open("C:\\Users\\wangx\\Downloads\\ch_06_files_and_exceptions\\ch_06_Files_and_Exceptions\\10co2008CO_err.txt","r")
next(fin)
a=[]
b=[]
for i in fin:
    i=i.strip()
    a.append(i.split("\t"))

for i in a:
    try:
        int(i[0].replace("/",""))
        int(i[1].replace(":",""))
        b.append(float(i[2]))
    except (IndexError,ValueError):
        continue
print(max(b))
print(min(b))
fin.close()