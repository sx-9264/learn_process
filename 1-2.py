def calc_way(a,b,c):
    return b * b - 4 * a * c

a,b,c = map(int, input().split())
print(calc_way(a,b,c))