#字符串+换行
print("君不见，黄河之水天上来，奔流到海不复回。\n君不见，高堂明镜悲白发，朝如青丝暮成雪。")

#变量
mom = "18183145160"
sister = "18183145150"
print(mom + sister)

#计算
result=1+2-3/4*5
print(result)

#对字符串求长度
print(len(mom))

#索引
print(mom[9])

#布尔类型
b1=False
b2=True

#空值类型
n=None

#type
print(type(mom))
print(type(b1))
print(type(n))

#input类型
user_weight = float(input("请输入您的体重（单位：kg） ： "))
user_height = float(input("请输入您的身高（单位：m）： "))
user_BMI = user_weight/user_height ** 2
print("您的BMI值为:" + str(user_BMI))

#条件
mood_index = int(input("你现在的心情指数是："))
if mood_index >=60 :
    print("这么开心？快分享给我")
else:  #相当于mood_index<=60
    print("为什么不开心？可以跟我说说吗？")
