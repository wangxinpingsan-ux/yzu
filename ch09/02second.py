from collections import Counter
import string
b=[]
fin=open("D:\\Users\\lucas\\Downloads\\ch_09_dictionaries_and_sets\\ch_09_Dictionaries_and_Sets\\gettysburg.txt","r")
for i in fin:
    for j in i.split():
        j=j.strip(string.punctuation+string.whitespace).lower()
        if j :
            b.append(j)
fin.close()
a=Counter(sorted(b))
for k,v in a.items():
    print(f"{k:10}{v}")
