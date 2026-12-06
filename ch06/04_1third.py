import csv
count=0
with open ("C:\\Users\\wangx\\Downloads\\ch_06_files_and_exceptions\\ch_06_Files_and_Exceptions\\Dengue_Daily_last12m_EN.csv",encoding="windows-1252",newline="") as f:
    reader=csv.reader(f)
    for i in reader:
        if i[5]=="Taipei City" or i[5]=="New Taipei City":
            print(i[0],i[3],i[4],i[5])
            count+=1
print("count ",count)