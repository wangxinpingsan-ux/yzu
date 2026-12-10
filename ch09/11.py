def has_dups(lst):
    
    lst = sorted(set(lst))
    a = []
    for i in lst:
        a.append(i)
    return a[::-1]
    


lst = input("enter ")
lst = lst.split()
lst = [int(i) for i in lst]
print(has_dups(lst))
