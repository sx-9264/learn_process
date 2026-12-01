#打印1-100的偶数
for i in range(2,101,2):
    print(i,end=" ")
print()


#1-n求和
n = int(input("请输入一个正整数n："))
a = 1
total = 0
while a <= n:
    total += a
    a += 1
print("1-n的总和为：",total)

#嵌套for循环——九九乘法表
for b in range(1,10):
    for c in range(1,b+1):
        print(f"{b}*{c}={b*c}",end="\t")
    print()

