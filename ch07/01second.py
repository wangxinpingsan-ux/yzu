def avg_list (lst):
    total=0
    count=0
    for i in lst:
        total+=float(i)
        count+=1
    return total/count

lst=[1,2.3,4.5,6]
print(avg_list (lst))