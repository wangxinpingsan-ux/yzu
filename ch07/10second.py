import csv
a=[]
count=0
with open ("C:\\Users\\wangx\\Downloads\\ch_06_files_and_exceptions\\ch_06_Files_and_Exceptions\\Dengue_Daily_last12m_EN.csv",encoding="windows-1252",newline="") as f:
    reader=csv.reader(f)
    for i in f:
        i=i.split(",")
        month=i[2].split("/")
        if i[3]=="F" and month[1]=="11" and month[0]=="2019":
            a.append((i[2],i[3],i[5]))
a.sort(key=lambda x :x[2])
for i in a:
    count+=1
    print(count," ".join(i))