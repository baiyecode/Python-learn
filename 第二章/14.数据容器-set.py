# 集合 set
# 无序的、不可重复、可修改的


# 不可重复，输出出来会自动去重
# 无序，输出和定义的顺序是不一样的
s1 = {"C", "D", "X", "T", "O", "U","D"}
print(s1)
print(type(s1))

# 空集合的定义不可以使用{ }，{ }表示的是空字典；
# s2 = { }    <class 'dict'> 字典
s2 = set()
print(type(s2))


# 由于集合是无序的，因此是不支持下标索引访问的。


# 常见方法:
# add():添加元素到集合，添加也是无序的
s1 = {100,200,300,400,500,600,700,800}
print(s1)

s1.add(1200)
print(s1)

# remove():移除集合中的指定元素(指定元素不存在将报错)
s1.remove(200)
print(s1)

# pop():随机删除集合中的元素并返回
e = s1.pop()
print(e)
print(s1)

# clear():清空集合
s1.clear()
print(s1)  # 空集合 set()

s2 = {"A","B","C","D","E","X","Y"}
s3 = {"C", "E", "Y", "Z"}
# difference():求两个集合的差集(存在于第一个集合，但不存在于第二个集合)
print(s2.difference(s3))  # 存在于s2但不s3
print(s3.difference(s2))  # 存在于s3但不在s2

# union():求两个集合的并集
print(s2.union(s3))  # 效果一样
print(s2.union(s3))

# intersection():求两个集合的交集
print(s2.intersection(s3))  # 效果一样
print(s3.intersection(s2))



# 根据提供的班级学生的选课情况，完成如下需求：


# 选修足球学生名单
football_set = {"王林", "曾牛", "徐立国", "遁天", "天运子", "韩立", "厉飞雨", "乌丑", "紫灵"}
# 选修篮球学生名单
basketball_set = {"张铁", "墨居仁","王林", "姜老道", "曾牛", "王蝉", "韩立", "天运子", "李化元", "厉飞雨", "云露"}
# 选修法语学生名单
french_set = {"许木", "王卓", "十三", "虎咆", "姜老道", "天运子",  "红蝶", "厉飞雨", "韩立", "曾牛"}
# 选修艺术学生名单
art_set = { "遁天", "天运子", "韩立", "虎咆", "姜老道", "紫灵"}

# 找出同时选修了法语和艺术的学生
# 交集操作
fa_set = french_set.intersection(art_set)
print(fa_set)

# 方式二：& 与
fa_set2 = french_set & art_set


# 找出同时选修了所有四门课程的学生

all_set = football_set & basketball_set & french_set & art_set
print(all_set)

# 找出选修了足球, 但是没有选修篮球的学生
# 差集操作
fb_set = football_set.difference(basketball_set)

# 方式二：- 差
fb_set2 = football_set - basketball_set
print(fb_set)
print(fb_set2)

# 方式三：集合推导式，语法{ 要添加的元素 for s in set1 if 条件}
fb_set3 = {s for s in football_set if s not in basketball_set}
print(fb_set3)


# 统计每一个学生选修的课程数量

# 获取学生名单
all_set = football_set.union(basketball_set).union(french_set).union(art_set)

# 方式二：| 并
all_set2 = football_set | basketball_set | french_set | art_set
print(all_set)  # 自动去重

# 每一个学生选修的课程数量
all_list = [*football_set, *basketball_set, *french_set, *art_set]
for s in all_set:
    print(f"{s} 选修了 {all_list.count(s)} 课程")

