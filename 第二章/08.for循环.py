# # for 循环
#
# # 遍历字符串 "Hello-Python"
# # 定义要遍历的字符串
# msg = "Hello-Python"
# # 遍历字符串,并处理
# for i in msg :
#     print(i)
# else:
#     print("循环结束")
#
#
# # range(..)语句的作用是什么?
# # 生成指定规则的数字序列
# # 用法：
# # range(end)            获取一个从0开始，到end结束的数字序列（不含end本身）
# # range(start,end)      获取一个从start开始，到end结束的数字序列（不含end本身）
# # range(start,end,step) 获取一个从start开始，到end结束的数字序列，step步长（不含end本身）
#
#
#
# # 计算1-100之间所有奇数之和。
#
# total = 0
# # for i in range(1,101):
# #     if i % 2 == 1:  # 奇数
# #         total += i
#
# # 简化
# for i in range(1,101,2):
#         total += i
#
# else:
#     print("1-100之间所有奇数之和",total)
#
#
# # 计算100-500之间所有3的倍数的数字之和。
#
# total = 0
#
# for i in range(100,501):
#      if i % 3 == 0:
#          total += i
# else:
#     print("100-500之间所有3的倍数的数字之和",total)
#
#
# # 嵌套循环：外层循环循环一次，内层循环循环一轮。
#
# """
#         需求：打印一个长度为m，宽度为n的长方形
#
#         如下:是一个长度为10，宽度为5的长方形
#         * * * * * * * * * *
#         * * * * * * * * * *
#         * * * * * * * * * *
#         * * * * * * * * * *
#         * * * * * * * * * *
# """
#
# m = int(input("请输入长方形的长度"))
# n = int(input("请输入长方形的宽度"))
#
#
# # print()自带换行效果
# # 其实print输出后结尾类似带了个换行符,用end相当于把换行符给替换成空格了
#
# for j in range(n):  # 控制行
#     for i in range(m):  # 控制列
#         print("*",end=" ")
#     print()



# 打印九九乘法表

# for j in range(0,10):  # 控制行
#     for i in range(0,10):  # 控制列
#         print("*",end=" ")
#     print()

# for j in range(0,10):  # 控制行
#     for i in range(0,j):  # 控制列
#         print("*",end=" ")
#     print()


for j in range(1,10):  # 控制行,第二个数
    for i in range(1,j+1):  # 控制列，第一个数
        print(f"{i} x {j} = {i * j}",end="\t")
    print()

# 需求1：根据输入的直角边的边长，打印等腰直角三角形
m = int(input("请输入直角边的边长"))
for j in range(1,m + 1):  # 控制行
    for i in range(1,j + 1):  # 控制列
        print("*",end=" ")
    print()

# for i in range(1, 6):
#     for j in range(1, i + 1):
#         print("*", end=" ")
#     print()

# 根据输入的数字，打印对应的数字金字塔
num = int(input("请输入数字: "))

for i in range(1, num+1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()


# 打印国际象棋棋盘

for i in range(8):
    for j in range(8):
        if (i + j) % 2 == 0:
            print("■", end="  ")
        else:
            print("□", end="  ")
    print()