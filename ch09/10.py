from collections import Counter
def has_dups(lst):
    lst=Counter(lst)
    for i in lst.values():
        if i > 1:
            return True
    return False
lst=input("enter ")
lst=lst.split()
print(has_dups(lst))