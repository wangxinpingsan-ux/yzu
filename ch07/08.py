def anagram(n1,n2):
    if sorted(n1)==sorted(n2):
        return True
    else:
        return False
s = input("input two words like a,b: ").lower()
s = s.split(",")
print(anagram(s[0], s[1]))

