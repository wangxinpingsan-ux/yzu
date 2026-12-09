from collections import Counter
import string
fin=open("C:\\Users\\wangx\\Downloads\\ch_09_dictionaries_and_sets (1)\\ch_09_Dictionaries_and_Sets\\gettysburg.txt","r")
b=[]
for i in fin:
    for j in i.split():
        j=j.strip(string.punctuation).lower()
        if j :
            b.append(j)
fin.close
a=Counter(b).most_common(5)
for i in range(5):
    print(f"{a[i][0]:5}",end=' ')
    print(a[i][1])

