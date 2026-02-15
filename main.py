# 1
n = int(input())
for i in range(1, n + 1):
    print("Son:", i)

# 2
n = int(input())
maxi = -10**9
for i in range(n):
    x = int(input())
    if x % 2 == 0 and x > maxi:
        maxi = x
print(maxi)

# 3
n = int(input())
mini = 10**9
for i in range(n):
    x = int(input())
    if x % 2 == 1 and x < mini:
        mini = x
print(mini)

# 4
n = int(input())
for i in range(1, n + 1):
    print(i, i % 3 == 0)

# 5
n = int(input())
s = 1
for i in range(1, n + 1):
    s += i
print(s)
