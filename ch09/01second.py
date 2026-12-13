from collections import Counter
import string
b=[]
fin=open("D:\\Users\\lucas\\Downloads\\ch_09_dictionaries_and_sets\\ch_09_Dictionaries_and_Sets\\gettysburg.txt","r")
for i in fin:
    i=i.split()
    for j in i:
        j =j.strip(string.punctuation+string.whitespace).lower() 
        if j :
            b.append(j)
fin.close()
print(Counter(b))
print(len(Counter(b)))