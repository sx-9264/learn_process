"""
n = int(input())
s = 0
i = 1.0

for i in range(1,n+1):
    s += 1/i
    i += 2

print(f"s = {s:.6f}")
自己写了一版，但是结果不太对
最后发现问题大概是在i+=2那里
"""

n = int(input())
s = 0

for i in range(1, n + 1):
    s += 1 / (2 * i - 1) #刚刚把前n项和分母本身的值给混淆了

print(f"sum = {s:.6f}")