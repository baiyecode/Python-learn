# if 条件判断
# 如果我的高考分数超过680，我就去清华读书。

# Python中是通过缩进来描述代码的归属的，归属于if代码块的语句，需要在前方缩进4个空格(按Tab键Pycharm会自动转为空格)。


# 定义变量
score = 628
# 条件判断
if score > 680: # 不成立就执行if代码块后面的代码
    print("欢迎你, 来清华读书")
    print("也恭喜你即将踏入精彩的大学生活")
print("-------------------")    # 不属于if代码块的语句



# 需求：结合前面学习的输入输出及if条件判断的知识，完成B站登录功能的实现（正确账号和密码为 18888888888/666888）。
# 提示用户输入账号和密码。
# 判断账号和密码是否正确，如果账号和密码都正确，则登录成功，进入B站首页。
# 如果账号和密码有一个错误，则登录失败，提示错误信息。

ok_account = "18888888888"
ok_password = "666888"

account = input("请输入B站账号")
password = input("请输入B站密码")

# # 账号密码正确，允许登录
# if account == ok_account and password == ok_password:
#     print("登录成功")
#     print("成功进入B站")
#
# # 判断账号和密码是否有错误的，如果有任何一个错误，则登录失败，提示错误信息
# if account != ok_account or password != ok_password:
#     print("登录失败，账号或密码有错误")


# if...else

if account == ok_account and password == ok_password:
    print("登录成功")
    print("成功进入B站")
else:
    print("登录失败，账号或密码有错误")



# 需求：根据用户输入的年份，判断这一年是闰年还是平年。
# 非整百年份‌，且能被4整除的年份是闰年
# ‌整百年份‌（如1900年、2000年）必须能被400整除才是闰年


year = int(input("请输入需要判断的年份"))

if (year % 100 != 0 and year % 4 == 0) or (year % 400 == 0):
    print(f"{year}是闰年")
else:
    print(f"{year}是平年")

# if语句进阶-if...elif...else

# 根据用户输入的数字，判断该数字是正数，还是负数，还是0？
# 如果 数字 > 0 ：正数
# 如果 数字 < 0 ：负数
# 否则：0

# if...elif...else结构
num = int(input("请输入数字："))
if num > 0:
    print(f"{num} 是 正数")
elif num < 0:
    print(f"{num} 是 负数")
else:
    print(f"{num} 是 0")


# 根据输入用户名、密码进行登录系统。
# 用户名、密码为 admin/666888 或 root/547527 或 zhangsan/123456，则输出登录成功
# 否则就提示用户名或密码错误

name = input("请输入用户名")
password = input("请输入用户密码")

if name == "admin" and password == "666888":
    print("admin登录成功")
elif name == "root" and password == "547527":
    print("root登录成功")
elif name == "zhangsan" and password == "123456":
    print("zhangsan登录成功")
else:
    print("登录失败，用户名或密码错误")


# 多行注释写法,三个"""包起来
""""
三角形类型判断：根据输入的三个边的边长(正整数)，判定是等边三角形、等腰三角形、普通三角形 ，还是不能构成三角形。
构成三角形的条件：两边之和大于第三边
三角形判定规则：
三个边都相等: 等边三角形
两个边相等: 等腰三角形
三个边都不相等: 普通三角形
"""

a = int(input("请输入第一个边的边长"))
b = int(input("请输入第二个边的边长"))
c = int(input("请输入第三个边的边长"))

if a + b > c and a + c > b and b + c > a:
    if a == b and b == c:
        print("是一个等边三角形")
    elif a == b or a == c or b == c:
        print("是一个等腰三角形")
    else:
        print("是一个普通三角形")
else:
    print(f"{a} {b} {c} 这三个边长不构成三角形")



# 北京市居民年度用电电费计算：根据输入的用电度数，计算电费
# 北京市居民电费采用阶梯电价计价方式，所谓阶梯电价是指按照用户消费的电量分段定价，用电价格随用电量增加呈阶梯状逐级递增的一种电价定价机制。
# - 阶梯电价规则：
#   1. 第一档：2880度以下，电费单价0.4883元/度
#   2. 第二档：2880-4800度，电费单价0.5383元/度
#   3. 第三档：4800度以上，电费单价0.7883元/度

usage_elec = int(input("请输入用电度数: "))

# 定义阶梯电价
first_max = 2880  # 第一档上限
second_max = 4800  # 第二档上限

first_price = 0.4883  # 第一档单价
second_price = 0.5383  # 第二档单价
third_price = 0.7883  # 第三档单价

total_cost = 0.0  # 总电费

# 使用if语句进行阶梯电价计算
if usage_elec <= first_max:
    # 全部在第一档
    total_cost = usage_elec * first_price
elif usage_elec <= second_max:
    # 第一档部分
    first_cost = first_max * first_price

    # 第二档部分
    second_usage = usage_elec - first_max
    second_tier_cost = second_usage * second_price
    total_cost = first_cost + second_tier_cost
else:
    # 第一档部分
    first_cost = first_max * first_price

    # 第二档部分
    second_usage = second_max - first_max
    second_cost = second_usage * second_price

    # 第三档部分
    third_usage = usage_elec - second_max
    third_cost = third_usage * third_price
    total_cost = first_cost + second_cost + third_cost

print(f"{usage_elec} 度的电费是: {total_cost} 元")