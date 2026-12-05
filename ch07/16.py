import random
def dice_roll():
    a=random.choices(range(1,7),k=1)
    return int(a[0])
one=0
two=0
three=0
four=0
five=0
six=0
for i in range(100000):
    a=dice_roll()
    if a==1:
        one+=1
    elif a==2:
        two+=1
    elif a==3:
        three+=1
    elif a==4:
        four+=1
    elif a==5:
        five+=1
    elif a==6:
        six+=1

print(f"1 {one/100000}")
print(f"2 {two/100000}")
print(f"3 {three/100000}")
print(f"4 {four/100000}")
print(f"5 {five/100000}")
print(f"6 {six/100000}")