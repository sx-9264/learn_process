a, b = map(int, input().replace(',', ' ').split())
print(str(a) * b)
#如果说只有空格和逗号存在于输入中，那这个就没什么问题了
#但如果不止有空格和逗号，暂时还不知道该怎么去处理