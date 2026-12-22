"""
    系统随机生成一个随机数
    用户根据提示猜数字，并将所猜的数字输入系统
    如果猜错，系统给出提示是猜大了，还是猜小了，然后继续输入猜的数字
    如果猜对，系统自动退出，游戏结束

    随机数使用 random


"""

import random

random_number = random.randint(1, 100)

while True:
    a = int(input("请输入你猜的数字"))
    if a == random_number:
        print("恭喜你，猜对了！")
        print("随机生成的数字是：", random_number)
        break
    elif a < random_number:
        print("猜小了")
    else :
        print("猜大了")



