def calc_money(used):
    if used <= 50:
        money = 0.53 * used
    else:
        money = 0.53 * 50 + (used - 50) * 0.58
    return money

used = int(input())
money = float(calc_money(used))
if used >= 0:
    print(f"cost = {money:.2f}")
else:
    print("Invalid Value!")