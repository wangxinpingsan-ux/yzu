from collections import Counter
n=input("enter ")

for i in Counter(n).most_common(1):
    print(f"{i[0]} {i[1]}")

