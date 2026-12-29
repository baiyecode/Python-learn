# 定义函数
"""
        def 函数名(参数列表):
            函数体
            ......
            return 返回值

        # 调用函数
        函数名(参数)

"""


# 函数定义时的参数列表与返回值语句是可有可无的(由需求确定)
# 函数必须先定义后调用执行（函数定义时，内部代码并未执行，在调用时才执行）

# 定义函数
def out_line():
    print('---------------------------')

# 调用函数
out_line()


# 参数和返回值
# 函数定义时如果有多个参数，多个参数之间使用逗号（,）分隔 。
# return 语句只有返回功能，而没有输出打印的功能，如果要输出，需要结合 print( ) 函数来实现 。


# 函数的说明文档（Docstring）是写在函数开头，
# 用三个引号包裹的字符串，用于解释函数的功能、参数、返回值等信息，方便调用者清楚函数的具体作用及细节。
# 鼠标悬浮在函数上，自动展示


# 计算圆的面积
def circle_area(r):  # 形参
    """
    该函数用于根据圆的半径, 计算圆的面积
    :param r: 圆的半径
    :return: 圆的面积
    """
    area = 3.14 * r * r
    return area

# 调用函数
c_area = circle_area(10)  # 实参
print(c_area)

# 计算长方形的面积
def rectangle_area(l, w):

    area = l * w
    return area

# 调用函数
r_area = rectangle_area(20, 10)
print(r_area)



#函数3:计算圆的面积，周长--半径---->如果返回值有多个，多个返回值之间逗号分隔--->多个返回值会封装到元组之中
def circle_area_len(r):
    # round() 四舍五入函数，后面跟上要保留的小数位数
    return round(3.14 * r * r, 1), round(2 * 3.14 * r, 1)

al = circle_area_len(10)
print(al)
print(type(al)) # 元组

area,len = circle_area_len(10) # 解包
print(area)
print(len)

# 函数嵌套
# 后进先出

def function_a():
    print("a ... before")
    function_b()
    print("a ... after")
def function_b():
    print("b ... before")
    function_c()
    print("b ... after")
def function_c():
    print("c ...")

function_a()


