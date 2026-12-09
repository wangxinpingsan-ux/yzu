import csv
from collections import Counter
Asia={}
America={}
Europe={}
with open ("C:\\Users\\wangx\\Downloads\\ch_09_dictionaries_and_sets (1)\\ch_09_Dictionaries_and_Sets\\COVID-19_data.csv",encoding="windows-1252",newline="") as f:
    read=csv.reader(f)
    next(read)
    for i in read:
        b=int(i[1])
        if i[7]=="Asia":
            if i[3] in Asia:
                Asia[i[3]]+=b
            else:
                Asia[i[3]]=b
        if i[7]=="America":
            if i[3] in America:
                America[i[3]]+=b
            else:
                America[i[3]]=b
        if i[7]=="Europe":
            if i[3] in Europe:
                Europe[i[3]]+=b
            else:
                Europe[i[3]]=b
for i in Counter(Asia).most_common(5):
    print("Asia",i[0],i[1])
for i in Counter(America).most_common(5):
    print("America",i[0],i[1])
for i in Counter(Europe).most_common(5):
    print("Europe",i[0],i[1])
