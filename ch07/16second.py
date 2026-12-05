import random
def dice_roll():
    count=[0]*7 
    for i in range(10000000):
        a=random.randint(1,6)
        count[a]+=1
    return count
a=dice_roll()
for i in range(1,7):
    print(a[i])