up = []
down = []
left = []
right = []
while True:
    n = input("enter ").lower()
    if n == "#":
        break
    n = n.split()
    if n[0] == "up":
        up.append(int(n[1]))
    if n[0] == "down":
        down.append(int(n[1]))
    if n[0] == "left":
        left.append(int(n[1]))
    if n[0] == "right":
        right.append(int(n[1]))
up=sum(up)
down = sum(down)
left = sum(left)
right = sum(right)
a = up - down
b = right - left
print(int(((a * a + b * b) ** 0.5) + 0.5))
