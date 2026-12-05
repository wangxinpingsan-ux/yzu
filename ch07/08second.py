def anagram(a,b):
    if sorted(a)==sorted(b):
        return True
    else:
        return False
a=input("enter ").lower()
b=input("enter ").lower()
print(anagram(a,b))