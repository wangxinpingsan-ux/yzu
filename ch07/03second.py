def has_dups(lst):
    for i in lst:
        if lst.count(i)>1:
            return True
    return False
lst=input("enter ")
lst=[int(i) for i in lst.split()]
print(has_dups(lst))