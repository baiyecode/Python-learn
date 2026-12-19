# 字面量的写法
print(100)      # 整数(int)
print(3.14)     # 浮点数/小数(float)
print(True)     # 布尔类型(bool),表达现实生活中的逻辑，真或假
print(False)    # 布尔类型(bool)
print("Hello World")    # 字符串(str),描述文本的一种数据类型
print(None)     # 空值(NoneType),表示空或无值，仅包含一个值None


# 布尔类型本质就是数字类型，在涉及到数学运算时，会自动将True转为1，False转为0。
print(True + 1)     # 2
print(False - 1)    # -1


print("------------------")

# 变量
num = 3.14
print(num)

# Python是动态类型语言，在程序运行时才进行类型检查
# 变量的类型可以在程序运行过程中改变,一个变量可以接收不同类型的值
# 但是项目开发中，推荐变量只存储一种类型的数据
num = num + 1
print(num)

num = "OK"
print(num)

num = True
print(num)

print("--------------------")

# 案例
# B 站课程播放量
# 课程基础播放量为：20.7 万
# 每月新增播放量为：50 万
# 请输出未来两个月每个月的播放总量？


# 基础播放量
base = 20.7
# 每月新增播放量
increase = 50
print("未来第一个月的播放量: = ",base + increase)
print("未来第二个月的播放量: = ",base + increase + increase)

# 可以一次性定义多个变量
base,increase = 30.7,100
print(base,increase)


print("--------------------")

# 标识符
# 只能包含字母（a-z，A-Z）、数字（0-9）、下划线（_）
# 不能以数字开头
# 不能使用关键字：True、False、None、and、or、if、else、elif、for、while 等
# 严格区分大小写，比如：age，Age，AGE 是三个变量

# True = 1  # 报错
# print(True)
true = 1
print(true)


print("--------------------")

# 需求
# 现有两个变量，分别为：a = 10， b = 20，现需要将这两个变量值交换，然后输出到控制台。

a = 10
b = 20

# a = b
# b = a
# print(a)
# print(b)

# 引入中级变量才能交换
c = a
a = b
b = c
print(a)
print(b)


print("--------------------")

# 现有三个变量，分别为：a = 100，b = 200，c = 300，
# 现需要将这三个变量值进行交换，将a,b,c的值分别赋值给c,a,b，并将其输出到控制台。


a,b,c = 100,200,300

temp = a # 100
a = b
b = c
c = temp

print(a,b,c)








