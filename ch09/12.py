def has_dups(lst):
    a = set(lst)
    if len(a)==len(lst):
        return False
    else:
        return True


lst = input("enter ")
lst = lst.split()
lst = [int(i) for i in lst]
print(has_dups(lst))
