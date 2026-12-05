import random 
def dice_roll():
    return random.randint(1,8)

win_num=int(input("enter "))
count=[0]*7
for i in range(10000):
    a=dice_roll()
    if a==7 or a==8:
        count[win_num]+=1
    else:
        count[a]+=1
for i in range(1,7):
    print(i,count[i]/10000)