import csv
from collections import Counter
nine={}
ten={}
eleven={}
with open ("C:\\Users\\wangx\\Downloads\\ch_09_dictionaries_and_sets (1)\\ch_09_Dictionaries_and_Sets\\COVID-19_data.csv") as f:
    read=csv.reader(f)
    next(read)
    for i in read:
        m=i[0].split("/")
        if m[1]=="09":
            v=int(i[1])
            if i[3] in nine:
                nine[i[3]]+=v
            else:
                nine[i[3]]=v
        if m[1]=="10":
            v=int(i[1])
            if i[3] in ten:
                ten[i[3]]+=v
            else:
                ten[i[3]]=v
        if m[1]=="11":
            v=int(i[1]) 
            if i[3] in eleven:
                eleven[i[3]]+=v
            else:
                eleven[i[3]]=v
        
n=Counter(nine).most_common(5)
t=Counter(ten).most_common(5)
e=Counter(eleven).most_common(5)
for i in n:
    print("202009",i[0],i[1])
for i in t:
    print("202010",i[0],i[1])
for i in e:
    print("202011",i[0],i[1])
