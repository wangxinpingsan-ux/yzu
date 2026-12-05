import random

while True:
    a=random.randint(1,1000)
    count=0
    while True:
        n=int(input("enter "))
        if n<a:
            print("too low ")
            count+=1
        elif n>a:
            print("too high")
            count+=1
        else:
            count+=1
            print("correct")
            print("count",count)
            break
    n=input("y or n")
    if n=="n":
        break
    else:
        continue