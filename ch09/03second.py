from collections import Counter
import string
fin=open("D:\\Users\\lucas\\Downloads\\ch_09_dictionaries_and_sets\\ch_09_Dictionaries_and_Sets\\gettysburg.txt","r")
b=[]
for i in fin:
    for j in i.split():
        j=j.strip(string.punctuation+string.whitespace).lower()
        if j :
            b.append(j)
fin.close()
a=Counter(b).most_common(5)
for i in a:
    print(f"{i[0]:10}{i[1]}")