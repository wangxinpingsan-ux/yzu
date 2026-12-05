import random
def dice_roll():
    a=random.randint(1,6)
    return a
count=[0]*7
for i in range(10000):
    count[dice_roll()]+=1
for i in range(1,7):
    print(i,count[i]/10000)