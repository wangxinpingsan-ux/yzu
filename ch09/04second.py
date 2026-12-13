from collections import Counter
import string
fin=open("D:\\Users\\lucas\\Downloads\\ch_09_dictionaries_and_sets\\ch_09_Dictionaries_and_Sets\\gettysburg.txt","r")
b=[]
for i in fin:
    for j in i.split():
        j=j.strip(string.punctuation).lower()
        if j :
            b.append(j)
fin.close()
print(set(b))