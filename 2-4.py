a,n = map(int,input().split())
s = 0
term = 0

for i in range(n):
    term = term * 10 + a
    s += term

print(f"s = {s}")