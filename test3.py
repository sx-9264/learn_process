def modify(x, lst):
    x = 100              # 重新绑定，外部不受影响
    lst.append(4)        # 原地修改，外部受影响

a = 1
b = [1, 2, 3]
modify(a, b)
print(a)                 # 1，未变
print(b)                 # [1, 2, 3, 4]，变了