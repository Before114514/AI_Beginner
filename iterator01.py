#############       迭代器    ################
##可迭代对象——可以通过for\in\...等语句遍历读取数据的对象；
# 满足条件：1、对象实现了__iter__()方法；2、__iter__()返回了迭代器对象
# 遍历\迭代——依次从对象中把元素一个个取出的过程


#可迭代数据类型：str、list、tuple、dict、set;
#不可迭代数据类型：int、float、bool

#备注：for循环原理：
# 1、先通过__iter__()方法获取可迭代对象的迭代器；
# 2、对获取到的迭代器不断调用__next__()方法获取下一个值并将其赋值给临时变量i



#isinstance(o,t)——判断一个对象是否是可迭代对象或者是否是已知数据类型,其中o为判断对象，t为判断类型，可为直接或间接类名、基本类型或元组
#使用前必须先导入相应模块
# from collections.abc import Iterable
# str1 = '123'
# a = isinstance(str1, Iterable)         #判断是否为可迭代类型
# b = isinstance(str1, (str,int))              #判断是否为字符串类型
# c = isinstance(str1, (int,bool))
# print(a)
# print(b)
# print(c)



##迭代器Iterator——可以记住遍历位置的对象，在上次停留的位置继续去执行；
#核心方法：__iter__()获取可迭代对象的迭代器;
#         __next__()一个个取元素，取完后引发一个异常

# li = [1, 2, 3]
#1、创建一个迭代器对象
# s = iter(li)                  #iter()方法调用对象的__iter__()，并将其返回结果作为自己的返回值
# print(s)                      #<list_iterator object at 0x000001CF57755540>
#
# #2、获取下一个数据
# print(next(s))               #1       next()方法调用对象的__next__()
# print(next(s))               #2
# print(next(s))               #3
# print(next(s))               #StopIteration     取完元素后引发异常

#第二种写法（魔法写法）
# m = li.__iter__()
# print(m)                      #<list_iterator object at 0x000002893BD56770>
#
# print(m.__next__())           #1
# print(m.__next__())           #2
# print(m.__next__())           #3
# print(m.__next__())           #StopIteration





#可迭代对象Iterable和迭代器Iterator的关系
#凡是可用作for循环的都是可迭代对象；
#凡是可用作next()方法的都是迭代器

# from collections.abc import Iterable,Iterator
# name = 'sajdj'
# print(isinstance(name, Iterable))              #True
# print(isinstance(name, Iterator))              #False
# #可迭代对象不一定是迭代器对象
# name = iter(name)           #将可迭代对象转化为迭代器对象
# print(isinstance(name, Iterable))              #True
# print(isinstance(name, Iterator))              #True
#迭代器对象一定是可迭代对象

##注意：dir()查看方法
#若一个对象拥有__iter__()，则为可迭代对象；若拥有__iter__()、__next__()，则为迭代器对象





##迭代器协议
#对象必须提供一个next()方法，执行该方法要么就返回迭代中的下一项，要么触发StopIteration异常



#自定义迭代器类
#核心__iter__()、__next__()

from collections.abc import Iterable,Iterator
##案例：创造一个实例，从1输出至5，自然数
###方法一：普通类
# class Test01(object):
#     def __init__(self):
#         self.num = 1
#
#     def funa(self):
#         print(self.num)
#         self.num += 1
#
# te = Test01()
#
# for i in range(5):
#     te.funa()
# print(isinstance(te,Iterable))            #False
#成功输出1,2,3,4,5，但注意te并非可迭代对象





###方法二：自定义迭代器
class Myiterator(object):
    def __init__(self):
        self.num = 1

    def __iter__(self):
        return self      #返回当前迭代器类的实例对象本身

    def __next__(self):

        #终止条件，给出异常
        if self.num == 10:
            raise StopIteration('终止迭代！！！')

        self.num += 1
        return self.num

# mi = Myiterator()
# print(isinstance(mi,Iterable))           #True
# print(mi)                  #<__main__.Myiterator object at 0x000001FC72506D80>
# # print(next(mi))
# # print(mi.__next__())       #这里next()和__next__()效果等同
# for i in mi:
#     print(i)



########################################################

###########   生成器   ##############
#其本质上依然是迭代器，但是可以一边循环一边计算

##1、生成器表达式
#与列表推导式类似
li = [i*5 for i in range(10)]
# print(li)                            #[0, 5, 10, 15, 20, 25, 30, 35, 40, 45]

#generator推导式
gen = (i*5 for i in range(10))
# print(gen)                             #<generator object <genexpr> at 0x00000207C88AECF0>
# print(next(gen))                       #利用next()方法取值，需多次
# for i in gen:                          #利用for循环取值
#     print(i)




##2、生成器函数
#使用yield关键字的函数就是生成器函数
###yield作用：
# 1、类似于return，将指定值或多个值返还给调用者；
# 2、yield语句每执行一次就返回一个结果，在每个结果中间挂起函数（位置指针），执行next()时再从挂起点继续往下执行（从哪里中断就从哪里启动）

##例子：实现列表元素的动态增长
###传统方法：
# l1 = []
# def test():
#     global l1                #这里其实global声明全局变量是多余的，因为l1定义在函数作用域外部，本身就是全局变量
#     l1.append(1)
#     print(l1)
#
# test()                     #[1]
# test()                     #[1, 1]


###生成器函数方法
# def gen():
#     print('开始生成！')
#     yield 1
#     yield 2
#     yield 3
# gen01 = gen()
# print(gen01)                         #<generator object gen at 0x000001DF22D31780>
# print(gen01.__next__())              #1
# print(next(gen01))                   #2


def gen2(n):
    l2 = []
    # for i in range(n):
    #     l2.append(i)
    a = 0
    while a < n:
        l2.append(a)
        yield a
        a += 1

    print(l2)

# gen2(4)                             #[0, 1, 2, 3]
print(gen2(5))                        #<generator object gen2 at 0x000001B3E5319220>
for i in gen2(5):
    print(i)



##总结：             可迭代对象iterable、迭代器iterator、生成器generator三者关系
#可迭代对象:指实现python迭代协议，可通过for\in...等循环进行遍历的对象，诸如list\dict\str....
#迭代器：可以记住遍历位置的对象，直观体现就是可以使用next()函数返回值，且迭代器只能往前不能后退，当遍历结束，next()会报出异常
#生成器：特殊的迭代器，一般配合yield使用

#可迭代对象包涵迭代器，迭代器又包涵生成器！！！！



