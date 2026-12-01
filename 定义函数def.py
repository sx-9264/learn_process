#定义函数
def bmi(weight,height):
    user_bmi = weight / (height ** 2)
    if user_bmi <= 18.5:
        category = "偏瘦"
    elif user_bmi <= 25:
        category = "正常"
    elif user_bmi <= 30:
        category = "偏胖"
    else:
        category = "肥胖"
    print(f"您的BMI值为：{user_bmi}")
    print(f"您的BMI分类为：{category}")
    return bmi

bmi(float(input("您的体重为：（单位kg）")),float(input("您的身高为：（单位m）")))



