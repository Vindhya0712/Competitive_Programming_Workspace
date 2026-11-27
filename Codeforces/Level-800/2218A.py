t = int(input())
for i in range(t):
    x = int(input())
    if x in range(-67, 67):
        y = x+1
        print(x if y < x else y)
