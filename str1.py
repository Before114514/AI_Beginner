###               变量
# ################################
# num1 = 10
# num2 = 20
# num3 = num1 + num2
#
# print(num3)
# print("num3")
#
#
#
# ###注意
# ###对于a = 666这行变量赋值命令，计算机首先在内存中分配一块区域a，并把数据666存储其中
# ###因此对于python而言，同一个变量可以多次赋值且数据类型可不同
#
# num3 = "aaa"
# print(num3)
#
from typing import final

from sympy.physics.units import length

##################################################

###         标识符
###标识符只能由“数字、字母、下划线_”构成，不能以数字开头、不能是关键字，且严格区分大小写

###         数值类型
###整型（int)——整数
# a = 1
# print(type(a))       ##type（）查询变量数据类型
#
# ###浮点型（float)——小数
# b = 1.1
# print(type(b))

###布尔型——逻辑门：一个为真True，一个为假False，大小写区分
###注意：布尔型可被视为整型，即True == 1，False == 0

# a = True
# b = False
# print(type(a),a+b,a+1)   #结果：<class 'bool'> 1 2


###复数型（complex)
# z = 1 + 2j


###字符串(str）——需要加上""、''


#############################################################################




# ###          占位符
# ###占据位置，按照一定格式输出字符串
# ###例如：%s——按照str类型输出、%d——按照整型输出、%f——按照浮点型输出
# name = "aaa"
# age = 22
# # print("你的名字是：%s，年龄：%d"%(name,age))
# ##   %6d——占6个字符位，多出的为空格；%06d——占6个字符位，多出的为0
# # print("你的名字是：%s，年龄：%06d"%(name,age))   #  你的名字是：aaa，年龄：000022
# print("%f"%age)          #22.000000   把整型转变为浮点型
# s = 1.5555555
# # print("%f"%s)            #  1.555556    %f默认小数点后6位，多出后四舍五入
# # print("%.4f"%s)            #  1.5556      %.4f默认小数点后4位
#
# print(f"这个数据{s}很准确！")


# a = 1
# b = 2
# print(f"安安是：{type(a),a},vv是{b}")
# print("安安是：%s,vv是%s"%(a,b))                 #这两者输出效果相同，但数据类型变了
# ############################################
########################################################



#########################################################
###########################################
####          运算符

##1、算数运算符
###  "  + 、-、*、/  "
###注意：其中，" / "为除法，商为浮点数且除数不为0
# print(1/1)              #1.0
#
# ###  "  //  " 为取整除，且向下取整
# print(7//3)            #2
#
# ###  "  %   "为取余数
# print(7%3)             #1
#
# ###  "  **  "为取幂
# print(2**2)            #4

##注意：以上运算中若存在浮点数，则结果也为浮点数！！！
###运算优先级： ** > *、/、//、% > +、-
###############################################

##2、赋值运算符
###将一个变量的值赋予另一个变量——> a = a+1   ==    a += 1
###同理：-=


##3、输入函数input()
###注意：input(prompt) 有且仅有一个输入参数prompt，为控制台提示语
# name = input("请输入你的名字：")
# print(name)
# print(type(name))           #input输入函数赋予的变量都为字符串str

##4、转义字符
# # \t  制表符——通常表示空1个字符，也称缩进
# print("你个\t老6")
# print("six\tstar")
#
# # \n 换行符
# ##注意：print(end = '\n') 多个print会默认换行
# ##可用print()实现换行
#
# # \r 回车符——将当前位置移至本行开头
# print("ssdssds\rfddf")            #fddf，将前面输出全部清空

# \\ 反斜杠符——打印\

#################################################################
#############################################






# ########################################################
# #########################################
# ####                 if 判断
# age = input("请输入你的年龄：\n")         #注意：此处age为str
# if int(age) < 18:                          #必须要有":"
#     print('未成年不得上网！')
# else:
#     print("Welcome!")
#
#
#
#
# ##   比较运算符
# ## “==、！=、>、<、>=、<=”
# #注意：比较运算符最终输出只有两个——True、False
#
# ##   逻辑运算符
# ## "and、or、not"
# s = int(age)
# if s < 18 and s > 10:
#     print("滚去学习！")
#
#
#
#
# ## if-else
# # age = input("请输入你的年龄：\n")         #注意：此处age为str
# # if int(age) < 18:                          #必须要有":"
# #     print('未成年不得上网！')
# # else:                                   #else后不能加任何条件
# #     print("Welcome!")
#
#
# ## if-elif                    #多个条件，只要某一层条件满足即停止
# if s < 18:
#     print("aaa")
# elif s > 18:
#     print("bbb")
# elif s < 25:
#     print("ccc")
# else:
#     print("ddd")
#
#
# ## if嵌套
# if s < 18:
#     if s > 10:
#         print("eee")
#     else:
#         print("fff")
# else:
#     if s < 25:
#         print("ggg")
#     else:
#         print("hhh")


####################################################
##############          while循环
# i = 0
# while i <= 5:
#     print("Welcome!")
#     i = i + 1               #必须要对循环变量进行控制，否则死循环
                            #死循环：While True

#应用：计算1-100的和
# i = 1
# sum = 0
# while i <= 100:
#     sum = i + sum
#     i = i + 1
# print(sum)

#####         While循环嵌套
# i = 1                    #外循环变量
# while i <= 5:
#     print(i)
#     i = i + 1
#     j = 1                #内循环变量，每进行一次外循环都需初始化内循环变量！
#     while j <= 3:
#         print(j)
#         j = j + 1

#####################################################
##########               for循环
##主要用于取值、取字符——遍历
# str = "sdascfvdsaf"
# for i in str:               #i为临时变量，可随便写
#     print(i)
#
#
# ## range(start,stop,step)函数
# # range(1,6)——默认步长1，且包前不包后，即1、2、3、4、5
# # range(5)——默认从0开始，即0、1、2、3、4
# for i in range(1,6):
#     print(i)

##应用：利用for循环计算1-100和
# sum = 0
# for i in range(1,101):
#     sum = sum + i
# print(sum)

####              break and continue
## break——中途退出结束整个循环
## continue——结束当前循环，进入下一循环
##注意：循环嵌套时尤为注意break、continue位于哪一层
#
# for i in range(1,5):
#     if i == 3:
#         # break
#         continue
#     print(i)

########################################################################################


########## 字符串运算 ###################
## 1、字符串拼接： “+”
# n1 = 'aaaa'
# n2 = 'bbbb'
# print(n1+n2)          ## aaaabbbb
# print(n1,n2,sep='')      #效果等价

## 2、重复输出： ‘*’
# n3 = 'ccc'
# print(n3*3,sep='\n')    ##ccccccccc  固定格式，sep无用
# print(f"{n3}\n"*3)     ##成功输出3行ccc

## 3、成员运算符——检查字符串中是否包含某个子字符串
# print(type(range(1,3)))           ##<class 'range'>

# in——包含返回True，不包含返回False
# # not in
# print('b' in n2)            #True
# print('bc' in n2)           #False


## 4、下标、索引
#格式：name[数字] 从左往右从0开始
# n4 = 'sdakdadk'
# print(n4[0])         #开头S
# print(n4[-1])        #末尾k   从右往左下标从-1、-2...
# print(n4[len(n4)-1]) #末尾k

## 5、切片——截取字符串中的某个部分
#格式：name[start:end:step]  且包前不包后！！！与range函数类似
# print(n4[1:4:2])  #dk
# print(n4[1:4])  #dak   n4[1]、n4[2]、n4[3]
# print(n4[2:])   #akdadk  截到底
# print(n4[:5])   #sdakd   截到n4[4]

#倒序
# print(n4[-1:])  #k 默认step = +1
# print(n4[:-1])  #sdakdad 依然包前不包后
# print(n4[-1:-5]) #无输出，原因：step默认+1，其绝对值表示切取间隔，正负代表方向（正-从右往左；负-从左往右）
# print(n4[-1:-5:-1])  #kdad



## 6、字符串其他应用
# find(子字符串，起始位置下标，结束位置下标）——用于在指定范围内查询，若有返回子字符串开头下标，若无返回-1
##注意：指定范围包前不包后！！！
n5 = 'sjadbjkabdnk'
# print(n5.find('ad'))          #2     起始位置下标，结束位置下标可省略
# print(n5.find('ad',3,9))      #-1
#
#
# # index(子字符串，起始位置下标，结束位置下标）——用法与find类似，区别在于若无直接报错
# # count(子字符串，起始位置下标，结束位置下标）——返回子字符串在母字符串中出现次数
# print(n5.count('d',1,12))   # 2
#
#
# # startswith(子字符串，起始位置下标，结束位置下标)——判断母字符串是否以某个字符串开头，是返回True，否返回False
# print(n5.startswith('ba'))   #False
# # endswith(子字符串，起始位置下标，结束位置下标)——判断母字符串是否以某个字符串结尾，是返回True，否返回False
# print(n5.endswith('nk'))     #True
#
#
# # isupper()——用于检测字符串中字母是否都为大写，是返回True，否返回False
# print(n5.isupper())       #False
# # islower()——同理，用于检测是否都为小写



#
# # replace(旧，新，替换次数)——替换
# n6 = '好好学习'
# print(n6.replace('好','天'))      #天天学习     替换次数可省略，默认全部替换！！！
# print(n6.replace('好','天',1))  #天好学习


# # split(分隔符，分割次数)——指定分隔符切割字符串，并以列表返回
# print(n6.split('好'))    #['', '', '学习']
# print(n6.split('好',1))   #['', '好学习']  分割次数可省略。默认全部分隔
# print(n6.split('h'))    #['好好学习']   若分隔符不在母字符串内，则以列表返回母字符串
#
#
# # capitalize()——仅把字符串首字母转化为大写
# print(n5.capitalize())          #Sjadbjkabdnk
# # lower()——把字符串所有字母转化为小写
# print('JASB'.lower())   #jasb
# upper()——把字符串所有字母转化为大写

#####################################################################################
########## 列表 ###################
##定义：记录一组有序项目的数据结构，类似于购物车
##格式： 列表名 = [元素1，元素2，元素3，....]
##注意：1、列表中各个元素的数据类型可不同                  ！！！
#      2、列表索引与字符串类似
#      3、列表也为可循环对象，可以遍历取值、切片等等        ！！！
# L1 = [1,2,'dcjk',1.2]
# print(type(L1))       #<class 'list'>
# print(L1[0],L1[3])    #1 1.2
#
# for i in L1:
#     print(i)         #1,2,'dcjk',1.2


#####列表操作 #####
##元素添加
#1、append()——整体追加元素
# print(L1.append('abcdef'))      #none   说明L1.append('abcdef')这个操作不返回变更后的L1
# L1.append('abcde')
# print(L1)              #[1, 2, 'dcjk', 1.2, 'abcde']
# #注意：append适用于各类型数据！
#
# #2、extend()——拆散追加元素
# L1.extend('abcde')
# print(L1)             #[1, 2, 'dcjk', 1.2, 'abcde', 'a', 'b', 'c', 'd', 'e']
# #注意：extend只适用可迭代数据类型！
#
# #3、insert()——指定位置插入元素
# L1.insert(2,'abcde')
# print(L1)             #[1, 2, 'abcde', 'dcjk', 1.2, 'abcde', 'a', 'b', 'c', 'd', 'e']
#
#
#
# ##修改元素
# #直接通过索引进行修改
# L1[2] = 'A'
# print(L1)           #[1, 2, 'A', 'dcjk', 1.2, 'abcde', 'a', 'b', 'c', 'd', 'e']
#
#
#
# ##查询元素
# #利用in
# print('vc' in L1)            #False

#注：列表也可以用index、count



##删除元素
#del
# L2 = [1,2,3,'sd']
# del L2               #删除整个列表
# print(L2)            #NameError: name 'L2' is not defined
# del L2[0]
# print(L2)              #[2, 3, 'sd']



#pop
# L2.pop()               #默认删除最后一项
# print(L2)              #[1, 2, 3]

# L2.pop(2)                #直接按索引删除
# print(L2)                #[1, 2, 'sd']



#remove
#按照元素的值进行删除,若删除项非列表元素则报错
#注：若元素重复，则默认删除左起第一个
# L2.remove(1)
# print(L2)            #[2, 3, 'sd']





##列表排序
#sort()——默认将列表从小到大进行排序，由于涉及到比较故而不适用于多类型的列表
# L3 = [1,2,3,'sd']
# # L3.sort()
# # print(L3)           #TypeError: '<' not supported between instances of 'str' and 'int'
#
#
# #reverse()——将列表倒序
# L3.reverse()
# print(L3)   #['sd', 3, 2, 1]






##列表推导式                      简便但可读性通用性较低，不推荐
#1、[表达式 for 变量 in 列表/可循环量]
# for i in range(1,6):
#     print(i)
#
# #等价于
# [print(i) for i in range(1,6)]
#
#
# #2、[表达式 for 变量 in 列表/可循环量 if条件]
# #例子：把1-10以内奇数存入列表                 [1, 3, 5, 7, 9]
# li = []
# for i in range(1,10):
#     if i%2 == 1:
#         li.append(i)
# print(li)
#
# #等价于
# [li.append(i) for i in range(1,10) if i%2 ==1]



##列表嵌套
# li2 = [1,2,'df',[6,7,8,'sd']]        #列表内的元素也可以是列表，本质上是多维数组的概念
# print(li2[3][2])               #8    双重索引




#######################################################################################
###########  元组、字典、集合  #################
##1、元组          与列表相比，元组只支持读取查询操作，不支持增删改！！！
#基本格式：元组名 = （元素1，元素2，...）
#注意：单个元素需要以','结尾，否则为int。不同元素数据类型可不同！！！
t1 = (1,2,'sdk',[1,2])
t2 = (1,)
t3 = ()         #空元组
# print(type(t1),type(t2),type(t3))   #<class 'tuple'> <class 'tuple'><class 'tuple'>
#
# print(t1[2],t1[1:4])    #sdk   (2, 'sdk', [1, 2])    元组索引与列表相似

##注意：元组和字符串类似，可以索引读取、切片

##元组应用
# 1、函数的参数和返回值；
# 2、格式化输出
# print('%s的年龄是%d' % (name,age))
# #等价于
# info = (name,age)
# print('%s的年龄是%d' % info)








##2、字典
#格式：dict = {key1:value1，k2:v2,...}     键值对形式，且键key唯一（键名重复会被覆盖），值value可重复
d1 = {'name':'sajj','age':18,'size':[1,2,3]}

# #操作：
# # 1、查询——字典无索引概念，只能用键名查询
# print(d1['age'])   #18   返回相应键对应的值，且若查键名不存在则报错
# #等价于：
# print(d1.get('age'))   #18   若键名不存在则返回none
#
# # 2、修改
# d1['age'] = 24
# print(d1)  #{'name': 'sajj', 'age': 24, 'size': [1, 2, 3]}   列表通过索引修改，而字典通过key修改
# ##注意：若所修改的key不存在，则自动新增
#
# # 3、新增
# d1['hobby'] = 'shopping'
# print(d1)   #{'name': 'sajj', 'age': 24, 'size': [1, 2, 3], 'hobby': 'shopping'}


# 4、删除
d2 = {'name':'sajj','age':18,'size':[1,2,3],'hobby': 'shopping'}
# del d2      #删除整个字典
# print(d2)   #name 'd2' is not defined   报错，因为d2不存在
#
# del d2['hobby']  #删除对应键值对，若键名不存在则报错
# print(d2)    #{'name': 'sajj', 'age': 18, 'size': [1, 2, 3]}


#clear()——清空整个字典，但保留空字典
# d2.clear()
# print(d2)    #{}


#pop()——删除对应键值对，若键名不存在则报错
# d2.pop('age')
# print(d2)     #{'name': 'sajj', 'size': [1, 2, 3]}

##其他常见操作
#1、len()——求长度
# print(len(d2))   #4  返回字典中的键值对数
#
# #2、keys()——返回所有键名
# print(d2.keys())   #dict_keys(['name', 'age', 'size', 'hobby'])  其中dict_keys为特殊的可遍历数据类型
#
# #3、vlaues()——返回字典里
# print(d2.values())  #dict_values(['sajj', 18, [1, 2, 3], 'shopping'])
#
# #4、items()——返回字典所含全部键值对，且为元祖形式
# print(d2.items())  #dict_items([('name', 'sajj'), ('age', 18), ('size', [1, 2, 3]), ('hobby', 'shopping')])

########################################




##3、集合
#基本格式：集合名 = {元素1，元素2，....}
s1 = {1,2,'sdj'}                                #集合具有无序性！！！
s2 = {}                 #空字典
s3 = set()              #空集合

##注意：1、集合具有无序性，因此无法修改集合元素
#      2、集合元素具有唯一性，可用于去重！！！
#      3、集合的操作仅增加和删除


#添加元素
s4 = {1,2,3,4}    #集合元素不能是列表或字典这种可变数据，只能为整型、字符串、元组这类不可变数据！！！
# s4.add(5)   #add()函数一次只能添加一个，但可以用元祖
# s4.add((5,6))
# s4.add(2)   #若添加的元素已经存在，则集合无变化
# print(s4)   #{1, 2, 3, 4, 5, (5, 6)}

#删除
#1、remove()  #选中需要删除的元素，若集合有则删除，无则报错
#2、pop() 默认删除根据哈希表排名的第一位元素
#3、discard()  选中的元素若在集合中即删除，不在也不会报错

#####################################
##4、交集并集
#集合元素具有唯一性
#交集——A&B
#并集——A|B



##################################################
##类型转化
#1、int()——只适用于纯数字字符串或浮点数转换为整型
# a = 1.2
# print(type(a))   #<class 'float'>
# print(int(a))    #1

#2、float()——纯数字转为浮点型
#3、str()——任何类型都可以转换为字符串
# a2 = [1,2,3]
# print(str(a2))   #[1, 2, 3]
# print(type(str(a2)))  #<class 'str'>


#4、eval()——执行一个字符串表达式并返回值，本质在于对字符串的“”进行剔除
# print(10+10)               #20
# print('10'+'10')           #1010
# print('10+10')             #10+10
# print(eval('10+10'))       #20
# print(eval("10+'10'"))     #报错，不支持int和str相加

##注意：eval()可以实现list、dict、tuple和str之间的转换！！！
# a3 = "[1,2,['sd',1,2]]"
# print(type(a3))       #<class 'str'>
# a4 = eval(a3)
# print(type(a4))       #<class 'list'>
# print(a4)             #[1, 2, ['sd', 1, 2]]



#5、list()——将可迭代对象转换为list，适用于str\tuple\dict\set
#str->list
# print(list('absdj'))      #['a', 'b', 's', 'd', 'j']
#
# #tuple->list
# print(list((1,2,3,4)))    #[1, 2, 3, 4]
#
# #dict->list
# print(list({'age':18,'name':[1,2,3]}))  #['age', 'name']
# #注意：dict转换为list会舍去值，只取键名作为list元素！！！
#
# #set->list
# print(list({1,'2',3,'a'}))  #[1, '2', 3, 'a']\[1, 3, '2', 'a']
#由于set具有无序性，因此输出结果每次不一样！


#######################################################################
## python的一些基础概念
#列表赋值
# li = [1,2,3]
# #li = {1,2,3}
# # li = {1:2,'ad':3}
# li2 = li
# print('li:',li)            #li: [1, 2, 3]
# print('li2:',li2)          #li2: [1, 2, 3]
# print('li内存地址：',id(li))  #2682455869504
# print('li2内存地址:',id(li2)) #2682455869504
# #修改li对应的列表
# li.append(4)
# # li.add(4)
# # li['b'] = 23
# print('修改后li:',li)      #修改后li: [1, 2, 3, 4]
# print('修改后li2:',li2)    #修改后li2: [1, 2, 3, 4]
# print('修改后li内存地址：',id(li))  #2682455869504
# print('修改后li2内存地址:',id(li2)) #2682455869504
#注意：python里的可变类型（列表\字典\集合）等赋值时，本质上变量名都是指针，所谓赋值其实赋的是数据的内存地址！尤其是对于嵌套中的内层！！！
#赋值->浅拷贝（绝大部分）：拷贝最外层的数据，内层嵌套只拷贝一个引用（指针）！因而两个变量外层数据独立，内层数据共享！
#    ->深拷贝：内外数据都拷贝！



#可变对象（list、dict、set）——存储空间保存的数据允许修改，而内存地址不变
#同理：不可变对象:int\float\str\bool\tuple

########################################################################################################





#######################   函数基础  ##########################
## 定义：实现特定功能且可以重复使用的程序块
## 结构：
# def 函数名()：
#     函数体

##返回值return作用：
# 1、函数执行结束后的结果，需配合print进行打印显示；
# 2、表示函数结束


def shop():
    print('购物')
    return '付了',50,'元'          #('付了', 50, '元')   return以元组形式返回多个值
# shop()
# print(shop())
# print('as'+'dc','ds'*2)



##形参&实参
# def 函数名(形参a,形参b):
#     函数体
# 函数名(实参1,实参2)

def fun1(a,b):
    return a+b
# print(fun1(1,2)+1)              #4


###参数细讲
##1、必备参数（位置参数）——传递和定义参数的顺序和个数必须一致
#格式：def fun(a,b):

##2、默认参数——为函数提供默认值，调用函数时可不传递默认参数的值
##注意：1、所有的位置参数都必须出现在默认参数前；               顺序很重要！！！
#      2、有指定参数值时传递指定参数，无指定时传递默认参数
#格式：def fun(a,b=2):
def fun2(a,b=1):
    print(a,b)
# fun2(200)

##3、可变参数——传入的参数数量可变，可以传入多个，也可以不传
#格式：def fun(*args):
#注意：print(*values)本身就是一个可变参数的函数

def fun3(*args):
    print(args)
    print(type(args))
# fun3(1)                        #(1,)                        可变参数以元组进行传递
# fun3(1,2,3,[1,2,3])     #(1, 2, 3, [1, 2, 3])


##4、关键字参数——以字典形式传递
#格式：def fun(**kwargs):
def fun4(**kwargs):
    print(kwargs)
# fun4()                    #{}
# fun4(name = 'as',age = 18)  #{'name': 'as', 'age': 18}   以“键=值”的形式输入参数
# fun4({'name' : 'as','age' : 18})   #TypeError: fun4() takes 0 positional arguments but 1 was given
                                   # 这里报错是因为输入的字典整体被视作一个位置参数




######################################
######  函数嵌套  ###########
##嵌套定义：                                             注意缩进！！！
def study():                 #外函数
    print('晚上学习')

    def course():            #内函数
        print('python')
    course()

# study()

##作用域——变量生效的范围（全局、局部）
###全局变量——函数外部定义的变量，在整个文件中都有效
###局部变量——函数内部定义的变量，仅在函数内部有效

# a = 20
def fun5():
    global a,b                  #将局部变量转换为全局变量
    a = 12
    print(a)
def fun6():
    b = 20
    print(b)
# fun5()              #12
# print(a)            #12
# fun6()              #20




###匿名函数
#语法：函数名 = lambda 形参：返回值（表达式）
##注意：lambda等价于def
def add(a,b):
    return a+b
# print(add(1,3))   #4
#等价于：
add = lambda a,b: a+b
# print(add(1,3))   #4

##lambda的参数形式
##无参数
# funa = lambda : "asa"
##一个参数
# funa = lambda name: name
# print(funa('sd'))
##默认参数
# funa = lambda name,a=19: (name,a)         #返回值以元组形式
##关键字参数
funa = lambda **kwargs : kwargs
# print(funa(name='sajj',age=18))   #{'name': 'sajj', 'age': 18}


from functools import reduce

# li2 = [1,2,3,43]
# def add(x,y):
#     return (x+y,)            #tuple不能和int算术计算
# s = reduce(add, li2)         #TypeError: can only concatenate tuple (not "int") to tuple
#
# print(s)


# print((1,)*5)                 #(1, 1, 1, 1, 1)
# print((1,)+5)                 #TypeError: can only concatenate tuple (not "int") to tuple



### 函数拆包
##定义：对于函数的多个返回值，去掉元组、字典、列表的形式，直接获取数据
tup = (1,2,3,4)
#方法一
# a,b,c,d = tup      #要求变量数与元组长度一致
# print(a,b,c,d)     #1 2 3 4

#方法二
# tua = (1,2,3,4,5,6)
# a,*b = tua          #先a单独取一个，剩余的全给b
# print(a,b)          #1 [2, 3, 4, 5, 6]    这里*与可变参数*args有异曲同工之妙，本质上类似于指针指向地址
# print(*b)           #2 3 4 5 6
##注意：这里b是个list，*b表示指向b地址的指针，直接读取了b的数据
# *c = tua
# print(c)            #SyntaxError: starred assignment target must be in a list or tuple
def funb(a,b,*args):
    print(a,b)                   #1 2
    print(args,type(args))       #(3, 4, 5, 6) <class 'tuple'>

# funb(1,2,3,4,5,6)    #
# funb(*tua)             #1 2     (3, 4, 5, 6) <class 'tuple'>


#################################################################################################
############  异常、模块、包 #############
##异常——python检测到错误，解释器无法继续运行，于是出现特殊提示语句
##     Traceback:追溯程序异常的位置；
#      xxxError:异常或错误类型

####异常捕获——即使出现异常，程序继续运行
##1、语法一
# try:
#     #可能出现异常的代码
# except:
#     #如果出现异常就执行此处代码

# try:
#    print(a)
# except Exception as e:      #Exception万能异常，可以捕获任意异常。"as e"就是把异常信息保存至变量e中！
#     print('有错误！')
#     print(e)               #name 'a' is not defined       此处e为异常信息！！！


##2、语法二
# try:
#     #可能出现异常的代码
# except:
#     #如果出现异常就执行此处代码
# else:                                   一般try里的代码无异常时，try和else同步运行！
#     如果没有捕获到异常就执行此处代码

##3、语法三
# try:
#     #可能出现异常的代码
# except:
#     #如果出现异常就执行此处代码
# else:                                   一般try里的代码无异常时，try和else同步运行！
#     如果没有捕获到异常就执行此处代码
# finally:                                可单独与try搭配使用
#     无论try有无异常，最终都会执行此处代码

#####自定义异常
##步骤：首先创建一个Exception('异常提示信息')对象；然后用raise抛出该对象（异常对象）
# raise Exception('此处是异常！')             #Exception: 此处是异常！


##例题：用户输入密码长度不够6位，就报异常
def login():
    pwd = input('请输入您的密码：')
    if len(pwd) >= 6 :
        return '密码输入成功！'
    e = Exception('密码长度不足，请重新输入！！！')
    raise e

try:                               #出现异常后仍确保程序继续运行
    print(login())
except Exception as e:
    print(e)






















