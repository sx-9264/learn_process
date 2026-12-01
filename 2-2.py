def f(x):
    if x != 0:
        x = 1/x
    else:
        x = 0
    return x

n = float(input())
result = f(n)
print(f"f({n:.1f}) = {result:.1f}")