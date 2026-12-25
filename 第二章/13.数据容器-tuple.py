# 元组的基本操作

# 元素可以重复、有序、不可以修改 (支持索引访问、切片)


# 定义
t1 = (80,95,87,425,999,824,56,80)

print(t1)
print(type(t1))


# 索引访问
print(t1[1])
print(t1[-1])


# 切片
print(t1[0:4:1])


# count( )：统计某元素在元组中出现的次数

print(t1.count(80))


# index( )：查找某个元素在元组中的索引位置(第一次出现的位置)

print(t1.index(80))


# 定义空元组

t2 = ()
print(t2)


# 一个元素的元组

# t3 = (100)

# 定义单元素元组时，需要在结尾加上逗号，比如 （'A',）
t3 = (7,)
print(t3)
print(type(t3))


# 组包和解包

# 定义元组, 组包
t1 = (5, 7, 9, 1)
# 定义元组, 组包
t2 = 5, 7, 9, 1

print(t1)
print(t2)

#    5  7  9  1
#    a  b  c  d
#    x  y     z
#    s  o
#    o        e
# 基础解包，有多少个元素就有多少个变量
a, b, c, d = t1
print(a, b, c, d)

# (*)扩展解包
# * 表示收集剩余的所有元素，允许我们处理不确定数量的元素（生成列表，以便于可以进行进一步处理）。
x, *y, z = t2  # x为5，y为[7, 9]，z为1
print(x,y,z)
s, *o = t2  # s为5，o为[7, 9, 1]
print(s, o)
*d, e = t2  # d为[5, 7, 9]，e为1
print(d, e)


# 现有两个变量，分别为：a = 10， b = 20，现需要将这两个变量值交换，然后输出到控制台。

a = 10
b = 20

# 组包，解包
# t1 = (b,a)
# a, b = t1

# a,b = (b,a)
a,b = b,a

print(a)
print(b)



# 现有三个变量，分别为：a = 100，b = 200，c = 300，现需要将这三个变量值进行交换，
# 将a,b,c的值分别赋值给c,a,b，并将其输出到控制台。

a = 100
b = 200
c = 300

c,a,b = a,b,c

print(c,a,b)
print(c)
print(a)
print(b)


# 根据提供的学生成绩单，完成如下需求：
# 计算每个学生的总分、各科平均分，然后一并输出出来。
# 统计各科成绩的最低分、最高分、平均分，并输出。
# 查找成绩优秀（平均分大于90）的学生，并输出。

# 学号    姓名      语文      数学      英语
# S001   王林       85        92       78
# S002   李慕婉     92        88       95
# S003   十三       78        85       82
# S004   曾牛       88        79       91
# S005   周轶       95        96       89
# S006   王卓       76        82       77
# S007   红蝶       89        91       94
# S008   徐立国     75        69       82
# S009   许木       86        89       98
# S010   遁天       66        59       72


# 元组定义
students =(

    ("S002","李慕婉",92,88,95),
    ("S003","十三",78,85,82),
    ("S004","曾牛",88,79,91),
    ("S005","周轶",95,96,89),
    ("S006","王卓",76,82,77),
    ("S007","红蝶",89,91,94),
    ("S008","徐立国",75,69,82),
    ("S009","许木",86,89,98),
    ("S010","遁天",66,59,72)
)


# {avg:.1f}   保留小数点后面一位小数


# 计算每个学生的总分、各科平均分，然后一并输出出来。

# 方式一
# for s in students:   # ("S001","王林",85,92,78)
#     name = s[1]
#     total = s[2] + s[3] +s[4]
#     avg = total / 3
#     print(f"{name}的总分是{total},平均分是{avg:.1f}")  # 保留小数点后面一位小数


# 方式二，元组解包
for id,name,chinese,math,english in students:   # ("S001","王林",85,92,78)
    total = chinese + math + english
    avg = total / 3
    print(f"{name}的总分是{total},平均分是{avg:.1f}")



# 统计各科成绩的最低分、最高分、平均分，并输出。

chinese_scores = [s[2] for s in students]
math_scores = [s[3] for s in students]
english_scores = [s[4] for s in students]

print(f"语文最低分是：{min(chinese_scores)},最高分是：{max(chinese_scores)},平均分是：{sum(chinese_scores)/ len(chinese_scores)}")
print(f"英语最低分是：{min(math_scores)},最高分是：{max(math_scores)},平均分是：{sum(math_scores)/ len(math_scores)}")
print(f"英语最低分是：{min(english_scores)},最高分是：{max(english_scores)},平均分是：{sum(english_scores)/ len(english_scores)}")


# 查找成绩优秀（平均分大于90）的学生，并输出。
# for s in students:   # ("S001","王林",85,92,78)
#     name = s[1]
#     total = s[2] + s[3] +s[4]
#     avg = total / 3
#     if avg > 90:
#         print(f"{name} 成绩优秀")

# 元组解包
for id,name,chinese,math,english in students:   # ("S001","王林",85,92,78)
    total = chinese + math + english
    avg = total / 3
    if avg > 90:
        print(f"{name} 是成绩优秀学生")