import random
def dice_roll(win_num):
    count = [0] * 9
    for i in range(100000):
        count[random.randint(1, 8)] += 1
    count[win_num]+=count[7]
    count[win_num]+=count[8]
    return count

win_num=int(input("enter "))
 
a=dice_roll(win_num)
for i in range(1,7):
    print(f"{i} {a[i]}")


