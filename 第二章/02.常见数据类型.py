# 常见数据类型  ---> type() 获取指定的字面量或变量的类型

print("Hello World")

print(type("Hello World"))  # str
print(type(10))     # int
print(type(3.14))   # float
print(type(True))   # bool
print(type(False))  # bool
print(type(None))   # NoneType

# 变量本身是没有类型的，type(变量)输出的类型是变量中存储的数据的类型 。
num = 100
print(num)
print(type(num))    # int


print("-------------------------")

# isinstance(数据，类型) --> 判定数据是否是指定的类型，如果是：bool 值 True,否则：False

print(isinstance(num,int))  # True
print(isinstance(num,float))    # False
print(isinstance(num,str))  # False


print("---------------------")

# 字符串
# 双引号定义
s1 = "Hello"

# 单引号定义
s2 = 'Python'

# 三引号定义(多行字符串)
s3 = """
  尊敬的客户:
     感谢您选择我们公司的产品。
     我们讲会为您竭诚的服务。
     祝好 ~
"""

print(s1)
print(s2)
print(s3)

print(type(s1))
print(type(s2))
print(type(s3))


print("-------------------------")

# 定义字符串  It's very good
# 转义字符  \'  \" \n  \t

# \' 单引号
print('It\'s very good')

print("It's very good")

# \" 双引号
print("Hello 的意思就是:\"你好\"")

print('Hello 的意思就是:"你好"')

# \n 换行
print("尊敬的客户:\n感谢您选择我们公司的产品。\n我们讲会为您竭诚的服务。祝好 ~")

# \t 缩进，缩进一个制表符（tab）的大小
print("\tHello World")



print("--------------")

# 字符串的拼接

# 直接使用（+）进行拼接
s1 = "人生苦短"
s2 = "我用Python"
print("吉多·范罗苏姆: " + s1 + " , " + s2)

# + 号可以用来拼接两个字符串，但是无法将非字符串与字符串进行拼接（非字符串类型需要转换为字符串类型）


# 根据自己的实际情况，输出个人的详细信息，具体结构如下：
# "大家好，我是涛哥，今年18岁，学习的专业是软件工程，爱好Python、Java"

# str(int数字)--->将int类型的数字转为字符串
name = "白夜"
age = 25
pro = "电子信息工程"
hobby = "Python、Java"
message = "大家好，我是" + name + "，今年" + str(age) + "岁，学习的专业是" + pro + "，爱好" + hobby
print(message)


# 通过 %占位符 的形式完成字符串和变量的快速拼接。（其中 % 表示我要占位，s表示将变量转为字符串放入占位的位置）
# 前面有多少个占位符（%s），后面就需要有多少个变量(或数据)，前后数量需要一致。
s1 = "涛哥"
print("大家好, 我是 %s , 欢迎大家进入Python课程的学习" % s1)


s1 = "人生苦短"
s2 = "我用Python"
print("吉多·范罗苏姆: %s , %s" % (s1,s2))



# 也可以通过 f"内容{变量/表达式}" 的形式来完成快速格式化。推荐
name = "涛哥"
print(f"大家好, 我是 {name}, 欢迎大家进入Python课程的学习")

s1 = "人生苦短"
s2 = "我用Python"
print(f"吉多·范罗苏姆: {s1} , {s2}")








