# input 语句（函数）的功能就是获取键盘输入的数据，具体的用法为：s = input(提示信息)
# print 语句(函数)的功能就是将数据输出到控制台，具体语法为：print(数据..)
# 无论键盘输入什么类型的数据，获取到的数据永远都是字符串类型 。
name = input("请输入您的姓名：")
print(f"欢迎您, {name}")

age = input("请输入您的年龄：")
print(f"您今年 {age} 岁")

print("-------------------------")

# 需求：小智的银行卡中有10000元，现在到ATM进行取钱操作，请根据输入的金额执行取钱操作，取钱完毕后，展示其银行卡余额。
# 步骤：
# 输入密码
# 输入取款金额
# 计算余额并输出

# 总金额
total = 10000

# 请输入密码
password = input("请输入密码")
print(f"密码正确，{password} ")

# 输入取款金额
money = input("输入取款金额")
# money 转换为 int 类型
money = int(money)
# 计算余额 balance
balance = total - money
print(f"取款{money},你的余额是{balance}")


print("--------------------")


# 需求：根据用户输入的两个数字，计算两个数之和，并将其输出到控制台。

a = input("请输入第一个数字")
b = input("请输入第二个数字")
a = int(a)
b = int(b)
print(f"这两个数字的和是{a+b}")

