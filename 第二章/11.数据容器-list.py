# 列表操作

# 可以存储不同类型的元素
# 元素有序、可以重复、元素可以修改

# 定义列表
s = [56,80,66,"A","Hello",True,None]

print(s)
print(type(s))

# 访问列表元素

# 获取
print(s[2])     # 正向索引，从0开始
print(s[-5])    # 反向索引，从-1开始

# 修改元素
s[2] = 67
print(s)

# 删除元素
del s[-2]
print(s)

# 遍历
for a in s:
    print(a)


# 列表切片

s = [56,80,66,"A","Hello",True,None]

# s[start:end:step]
# start：开始索引，不指定默认为0（第一个元素的索引）
# end：结束索引，不指定默认为列表长度(直到列表末尾)
# step：步长，不指定默认为1

s1 = s[0:3:1]
# s1 = s[:3:1]    # 默认为0，可以省略
# s1 = s[:3:]
# s1 = s[:3]      # 步长默认为1，可以省略
# s1 = s[3]       # 第一个 ：不能再省略了，不然就变成取元素了


print(s1)
print(type(s))

s = [56,80,66,"A","Hello",True,None]

s2 = s[0:5:2]
print(s2)


# 列表list常用方法

# 列表定义
s = [56, 90, 88, 65, 90100, 209, 72, 145]
print(s)

# append():在列表尾部追加元素
s.append(188)
print(s)

# insert():在指定索引之前，插入元素
s.insert( 2,80)
print(s)

# remove():移除列表中第一个匹配到的元素
s.remove(90)
print(s)

# pop():删除列表中指定索引位置的元素并返回(如果未指定，默认删除最后一个)
e = s.pop(1)
print(e)

e = s.pop()
print(e)

print(s)

#sort():排序,默认从小到大
s.sort()
print(s)

#reverse():反转列表元素
s.reverse()
print(s)

# 排序降序，从大到小
s.sort(reverse=True)
print(s)  # [3, 2, 1]



# 将用户输入的10个数字，存储到一个列表中，并将列表中的数字进行排序, 输出其中的最小值、最大值 和 平均值。

s = []

# 存储
for i in range(10):
    num = int(input("请输入10个数字"))
    s.append(num)

print(s)

# 排序
s.sort()
print(s)

# 最大、最小和平均值
print("最小值是",s[0])
print("最大值",s[-1])
print("平均值",sum(s)/len(s))



# 合并两个列表中的元素，并对合并的结果进行去重处理(去除列表中的重复元素)。


#  定义列表
num_list1 = [19, 23, 54, 64, 875, 20, 109, 232, 123, 54]
num_list2 = [55, 80, 72, 35, 60, 123, 54, 29, 91]

# 合并列表

# 使用+运算符直接合并
# 使用*进行解包操作(解包指将列表这一类数据容器解开成独立的元素)
# 组包：将多个值合并到一个容器
# num_list = [*num_list1,*num_list2]

num_list = num_list1 + num_list2

print(num_list)

# 去重

new_list = []

for num in num_list:
    if num not in new_list:     # 判断是否存在在new_list
        new_list.append(num)

print(new_list)



# 生成1-20的平方列表。

# 方法一
new_list = []

for num in range(1,21):
    new_list.append(num ** 2)

print(new_list)


# 方法二，列表推导式就是按照一定规则快速生成一个列表的方法
# 格式1：列表名称=[要插入列表的数据 for i in 列表]


new_list = [num ** 2 for num in range(1,21)]
print(new_list)


# 从如下数字列表中提取所有偶数，并计算其平方，组成一个新的列表
# 定义列表
# 格式2：列表名称=[要插入列表的数据 for i in 列表 if 条件]
num_list = [19, 23, 54, 64, 87, 20, 109, 232, 123, 43, 26, 55, 72]

new_list = [i ** 2 for i in num_list if i % 2 == 0]






# 1. 将如下多个列表合并为一个列表，并去重重复元素，排好序（升序）后输出到控制台。
list1 = ['M', 'A', 'C', 'E', 'F', 'G', 'H', 'L', 'N', 'I', 'J', 'K', 'O']
list2 = ['X', 'Z', 'T', 'Y', 'D', 'E', 'F', 'G']
list3 = ['W', 'A', 'S', 'D']

merge_list = [*list1, *list2, *list3]
print("合并后的原始列表为: ", merge_list)

new_list = []

for item in merge_list:
    if item not in new_list:
        new_list.append(item)

print("去重后的列表为: ", new_list)

new_list.sort()
print("排序后的列表: ", new_list)


# 2. 将如下列表中能被3 或 5整除的元素提出来，并获取这些数字对应的平方，组成一个新的列表。
list4 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30]

new_list = [i**2 for i in list4 if i % 3 == 0 or i % 5 == 0]
print(new_list)


# 3. 将如下列表中的正数提取出来，封装为一个新的列表。
list5 = [11, 2, 31, 4, -5, 15, 17, 28, 49, 10, -11, 16, 54, -14, 36, -16, 87, -39]

new_list = [i for i in list5 if i > 0]
print(new_list)
