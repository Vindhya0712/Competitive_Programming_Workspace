t = int(input())
for i in range(t):
    string = input().upper()
    print("YES" if string.count('Y') <= 1 else "NO")