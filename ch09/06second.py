import csv
from collections import Counter
nine={}
ten={}
eleven={}
with open ("d:\\Users\\lucas\\Downloads\\ch_09_dictionaries_and_sets\\ch_09_Dictionaries_and_Sets\\COVID-19_data.csv") as f:
    read=csv.reader(f)
    next(read)
    for i in read:
        i[0]=i[0].split("/")
        if i[0][1]=="09":
            a=int(i[1])
            if i[3] not in nine:
                nine[i[3]]=a
            else:
                nine[i[3]]+=a
        if i[0][1]=="10":
            a=int(i[1])
            if i[3] not in ten:
                ten[i[3]]=a
            else:
                ten[i[3]]+=a
        if i[0][1]=="11":
            a=int(i[1])
            if i[3] not in eleven:
                eleven[i[3]]=a
            else:
                eleven[i[3]]+=a
n=Counter(nine).most_common(5)
t=Counter(ten).most_common(5)
e=Counter(eleven).most_common(5)
for i in n:
    print("202009",i[0],i[1])
for i in t:
    print("202010",i[0],i[1])
for i in e:
    print("202011",i[0],i[1])