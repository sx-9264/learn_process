#列表
shopping_list = []
shopping_list.append("keyboard")
shopping_list.append("apple")
shopping_list.append("peer")
shopping_list.remove("keyboard")
print(shopping_list)
print(len(shopping_list))
print(shopping_list[0])
print(shopping_list.index("apple"))

price = [500,700,259,366]
a1 = max(price)
a2 = min(price)
a3 = sorted(price)
print(a1)
print(a2)
print(a3)
print(price[0:3:2])
b = price.copy()
print(sum(price))

lst1 = [i for i in range(1,10)]
print(lst1)

lst2 = ['even' if x%2==0 else 'odd' for x in range(5)]
print(lst2)

b1,b2,b3,b4 = 4,7,5,10
lst3 = [b1,b2,b3,b4]
min_money = min(b1,b2,b3,b4)
lst4 = lst3.remove(min_money)
print(lst4)