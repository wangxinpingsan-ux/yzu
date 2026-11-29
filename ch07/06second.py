def alternating(lst1,lst2):
    a=[]
    if len(lst1)>len(lst2):
        for i in range(len(lst2)):
            a.append(lst1[i])
            a.append(lst2[i])
        for i in range(len(lst2),len(lst1)):
            a.append(lst1[i])
    else:
        for i in range(len(lst1)):
            a.append(lst1[i])
            a.append(lst2[i])
        for i in range(len(lst1),len(lst2)):
            a.append(lst2[i])
    return a
lst1 =[1, 2, 3]
lst2 =[4, 5, 6, 7, 8]
print(alternating(lst1,lst2))

