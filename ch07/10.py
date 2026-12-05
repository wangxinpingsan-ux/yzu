import csv
with open ("C:\\Users\\wangx\\Downloads\\ch_06_files_and_exceptions\\ch_06_Files_and_Exceptions\\Dengue_Daily_last12m_EN.csv",encoding="windows-1252",newline="") as f:
    readcsv=csv.reader(f)
    next(readcsv)
    a=[]

    for i in readcsv:
        b=i[2].split("/")
        if i[3]=="F" and b[0]=="2019" and b[1]=="11":
            a.append((i[2],i[3],i[5]))
a.sort(key=lambda x :x[2])
count=0
for i in a:
    count+=1
    
    print(count,i[0],i[1],i[2])
print("count",count)