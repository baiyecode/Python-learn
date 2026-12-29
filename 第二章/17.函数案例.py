# 定义一个函数：根据传入的底和高计算三角形面积的函数（三角形面积 = 底 * 高 / 2）。
def triangle_area (base, height):
    """
    根据传入的底和高计算三角形面积的函数（三角形面积 = 底 * 高 / 2）。
    :param base: 底长
    :param height: 高度
    :return: 三角形面积
    """
    return base * height / 2

print("面积是：",triangle_area(30,20))



# 定义一个函数：计算传入的字符串中元音字母的个数（元音字母为 aeiouAEIOU）。
def vowel_count (s):
    """
    计算传入的字符串中元音字母的个数
    :param s: 传入的字符串
    :return: 元音字母的个数
    """
    num = 0

    for c in s:
        if c in 'aeiouAEIOU':
            num += 1

    return num

print(vowel_count("Hello,World!"))

# round() 四舍五入函数，后面跟上要保留的小数位数

# 定义一个函数：计算传入的班级学员高考成绩列表中成绩的最高分、最低分、平均分(保留1位小数)，并返回。
def calculate_score(score_list):
    max_score = max(score_list)
    min_score = min(score_list)
    avg_score = round(sum(score_list) / len(score_list),1)
    return max_score,min_score,avg_score

score_list =[570,688,799,590,832]
max_score,min_score,avg_score = calculate_score(score_list)
print(max_score,min_score,avg_score)


# 定义一个函数：完成时间转换功能，将传入的秒转换为小时、分钟、秒。

def seconds_to_hms(seconds):
    """
    将秒数转换为小时、分钟、秒
    参数:
        seconds: 整数或浮点数,表示总秒数
    返回:
        tuple: (小时, 分钟, 秒)
    """
    # 处理负数情况
    if seconds < 0:
        raise ValueError("秒数不能为负数")

    # 转换为整数(向下取整)
    seconds = int(seconds)

    # //	整除运算,获取完整的小时/分钟数
    # %	    取模运算,获取剩余秒数

    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60

    return hours, minutes, secs


print(seconds_to_hms(7325))  # (2, 2, 5)

"""
    // 负责问"能装几个整份"，% 负责问"装完后还剩多少"；
    从大到小（小时→分钟→秒）依次用 // 取商、用 % 把余数交给下一层继续分。
    每一层都只处理上一层的"剩余量"，这就是为什么分钟那步要先 % 3600 再 // 60。
"""

# 因为 1 小时 = 3600 秒。
# 7325 里能装下 2 个完整的 3600（7200 秒），剩下 125 秒装不下第 3 个小时了，所以 // 得 2。

# 7325 % 3600 = 125，正好是"拿掉整小时后剩下的秒数"（也就是 125 秒）。
# 这 125 秒里，每 60 秒是 1 分钟，所以 125 // 60 = 2，即 2 个完整分钟（120 秒），还剩 5 秒。

# 一个数除以 60 的余数，就是"分完所有整分钟之后剩下的秒数"。
# 这跟先算小时还是先算分钟无关——秒级余数永远是 总秒数 % 60，因为 60 是秒这一层的最小单位。
# 结果：(2, 2, 5)，即 2 小时 2 分 5 秒。


