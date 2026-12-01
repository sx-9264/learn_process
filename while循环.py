print("您好，我是一个计算平均值的计算器。")
total = 0
count = 0
a1 = input("请输入数字（结束请输入end）: ")
while a1 != "end":
    num = float(a1)
    total += num
    count += 1
    a1 = input("请输入数字（结束请输入end）: ")
if count == 0:
    result = 0
else:
    result = total/count

print("您输入的数字平均值为" + str(result))