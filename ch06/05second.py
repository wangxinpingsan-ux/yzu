try:
    total=0
    count=0
    fin=open("d:\\Users\\lucas\\Desktop\\yzu\\numbers.txt","r")
    for i in fin:
        i=i.strip()
        try:
            i=int(i)
            total+=i
            count+=1
        except ValueError:
            continue
    fin.close()
    print(total/count)
except FileNotFoundError:
    print("invalid")