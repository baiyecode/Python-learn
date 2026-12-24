# 字符串

# 不可变性（无法修改）、有序性、可迭代性

# 基本操作

s = "Hello-Python"

print(s)
print(type(s))
print(s[4])
print(s[-8])

# 遍历
for i in s:
    print(i)

# 切片
print(s[0:5:1])
print(s[:5:1])
print(s[:5])


print(s[6:12:1])  # 要包含尾，所以需要12
print(s[6::1])  # 截取到末尾的话可以把结束索引省略掉

# 步长
# 正数：从前往后截取
# 负数：从后往前截取，只能把索引也是负数去截取

print(s[-1:-7:-1]) # nohtyP
print(s[::-1])  # 反转输出字符串


# 字符串常用方法


S=" Hello-Python-Hello-World "
# find() 查找指定字符串第一次出现的索引位置
index = S.find("-")
print(index)

# count() 统计子字符串在指定字符串中出现的次数
c = S.count("o")
print(c)

# upper()转为大写
su = S.upper()
print(su)

# lower()转为小写
sl = S.lower()
print(sl)

# split()将字符串按照指定字符串切割-列表
slist = S.split("-")
print(slist)

# strip()去除字符串两端的空格
ss = S.strip()

# replace()将字符串中的指定子串替换为新的内容
sr = S.replace("-","_")
print(sr)

# startswith()/endswith()判断字符串是否是以指定的字符串开头/结尾，返回布尔值
print(S.startswith("Hello"))
print(S.endswith("Python"))


print("---------------")
print(S)   # 原本的字符串不会变化



# 邮箱格式验证：用户输入一个邮箱, 验证邮箱格式是否正确(包含一个@和至少一个.),
# 如果输入正确, 输出"邮箱格式正确", 否则输出"邮箱格式错误"。


email = input("请输入邮箱")

# 方式一：
if email.count("@") == 1 and email.count(".") >= 1:
    print("邮箱格式正确")
else:
    print("邮箱格式错误")


# 方式二，使用 in
if email.count("@") == 1 and "." in email:
    print("邮箱格式正确")
else:
    print("邮箱格式错误")



print("---------------")



# 需求1：输入一个字符串, 判断该字符串是否是回文(两边对称)

# 1. 输入一个字符串, 判断该字符串是否是回文(两边对称) 。  "黄山落叶松叶落山黄"  "上海自来水来自海上"
s = input("请输入一个字符串: ")

# 方式一(双指针法): 思路是从两边向中间遍历, 基于索引获取两边字符对比, 如果两边的字符不相等, 则不是回文, 否则是回文。
left = 0 # 左索引
right = len(s) - 1 # 右索引
flag = True

while left < right:
    if s[left] != s[right]:
        flag = False
        break
    left += 1
    right -= 1

if flag:
    print(f"'{s}' 是回文")
else:
    print(f"'{s}' 不是回文")


# 方式二:
if s == s[::-1]:
    print(f"'{s}' 是回文")
else:
    print(f"'{s}' 不是回文")


# 需求2：将用户输入的10个字符串, 反转后全部转换为大写, 然后记录在列表中, 最后将列表内容，遍历输出出来。

# 2. 将用户输入的10个字符串, 反转后全部转换为大写, 然后记录在列表中, 最后将列表内容，遍历输出出来。
s_list = []

for i in range(10):
    s = input("请输入一个字符串: ")
    s_list.append(s[::-1].upper())
print("输入的字符串列表为:", s_list)

print("--------------------------------")

print("反转后的字符串列表为:")
for s in s_list:
    print(s)