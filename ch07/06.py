def alternating (lst1,lst2):
    len1=len(lst1)
    len2=len(lst2)
    m=min(len1,len2)
    a=[]
    for i in range(m):
        a.append(lst1[i])
        a.append(lst2[i])
    if len1>len2:
        for i in range(m,len1):
            a.append(lst1[i])
    else:
        for i in range(m,len2):
            a.append(lst2[i])
    return a
lst1 =[1, 2, 3]
lst2 =[4, 5, 6, 7, 8]
print(alternating(lst1,lst2))