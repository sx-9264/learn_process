import random

target = random.randint(1, 100)
count = 0

while count < 7 :
    guess = int(input("请输入你猜的数字（1-100）："))
    count += 1
    if guess == target:
        print("猜中了！太厉害了！")
        break

    elif guess < target:
        print(f"太小了，你还有{7-count}次机会")

    else:
        print(f"太大了，你还有{7-count}次机会")

else:
    print("很遗憾您的机会用完了，正确答案是：",target)