################### 面向对象 #################
####类与对象
##语法
#class 类名：
#     代码块（属性、方法）
#类名.代码

##实例化对象
#对象名 = 类名()

# class student:
#     # 类属性
#     age = 18
#     height = 180
#     weight = 150
#
#     # 类方法
#     def login(self):              #类方法必须至少要有个self参数（第一序位），执行对象实例化时默认把调用类方法的对象地址传递给self
#         print('开始登录程序！')
#         print(f'登录名：{self.name}，年级是{self.level}，年龄是{self.age}')
#         # print(self)
#         # print(self.age)           #self与对象地址一致，可等价视为对象，可调用类属性、类方法
#
#
# li = student()
# wu = student()
# print(li.age)           #18
# print(li)               #<__main__.student object at 0x00000210B1A069F0>   对象在内存中的地址
# print(wu)               #<__main__.student object at 0x00000210B1A06AB0>   不同的对象


# print(li)                 #<__main__.student object at 0x00000197A5E26990>
# li.login()                #开始登录程序！
                          # <__main__.student object at 0x00000197A5E26990>  li和类方法中的self一致，说明对象地址进行传递！！！

##实例属性
# li.level = 3
# li.name = 'aaa'
# li.login()                 #登录名：aaa，年级是3，年龄是18
# # print(wu.name)             #AttributeError: 'student' object has no attribute 'name'
# print(student.name)          #AttributeError: type object 'student' has no attribute 'name'
##注意：类属性属于类中公用，不同实例对象均可调用，且实例对象A进行修改后，对象B调用时依然为初始，不受A影响；
#      而实例属性为特定对象私有，其他对象或类都无法调用 ！！


##构造函数__init__()
#作用：用于属性初始化或者赋值操作，类中实例化对象时自动启动

# class info:
#     #类属性
#     #age = 18
#     #height = 180
#     #weight = 150
#     def __init__(self,name,age):           #初始化自动运行
#         print('进行属性初始化！！！')
#         #实例属性
#         self.name = name
#         self.age = age
#         self.level = 3
#
#     def player(self):
#         print(f'{self.name} 的游戏等级为 {self.level} 级！！！')
#
#     def login(self):
#         print(f'{self.name} 的年龄是{self.age}')
#
# zh = info('ss',22)
# zh.player()
# zh.login()


##析构函数__del__()
#删除对象时自动调用或者对象运行结束时会启动，用于判断函数或者模块什么时候结束
# class stu:
#     def __init__(self):
#         print('开始')
#
#     def __del__(self):
#         print('结束')


# s1 = stu()
# print('第一行')
# print('第二行')

# 开始
# 第一行
# 第二行
# 结束


# s1 = stu()
# print('第一行')
# del s1
# print('第二行')

# 开始
# 第一行
# 结束
# 第二行

#####################################################################

################# 封装  ######################
##面向对象三大特性：封装、继承、多态
#封装：隐藏一些内部属性和方法，不被外部发现

#隐藏属性——仅允许类内部使用，无法通过对象访问，在属性名或方法名前加上__
# class student:
#     age = 20            #类属性
#     __name = 'aaa'      #隐藏属性

# su = student()
# print(su.age)
# print(su.__name)      #AttributeError: 'student' object has no attribute '__name'       无法直接访问隐藏属性

#访问隐藏属性的方法一
# 隐藏属性实质上是把属性名修改为‘_类名__属性名’
# print(su._student__name)           #aaa
# su._student__name = 'bbb'
# print(su._student__name)           #bbb
# print(student._student__name)      ##aaa    依然保持类属性的独立性

#访问隐藏属性的方法二
# class student:
#     age = 20            #类属性
#     __name = 'aaa'      #隐藏属性
#
#     def info(self):
#         print(f'{student.__name}的年龄是{student.age}')
#
# su = student()
# su.info()                #aaa的年龄是20  成功访问隐藏数据




#私有属性/方法
##注意：1、xxx（普通属性、方法）若为类中定义，则类可以在任意地方使用
#      2、__xxx（隐藏属性）若定义在类中，则外部无法直接访问，子类不会继承；另一个py文件使用from xxx import *导入时也无法导入；
#      _xxx（声明私有属性、方法）若定义在类中，外部可以访问，子类可以继承；另一个py文件使用from xxx import *导入时也无法导入；

# class student:
#     age = 20            #类属性
#     __name = 'aaa'      #隐藏属性
#     _weight = 150       #私有属性
#
#     def __info(self):          #隐藏方法
#         print('这是隐藏方法')
#
#     def info1(self):           #类方法
#         print(f'{student.__name}的年龄是{student.age}')  #aaa的年龄是20
#         # print(f'{self.__name}的年龄是{student.age}')     #aaa的年龄是20
#         # student.__info(self)                #内部调用隐藏方法一
#         self.__info()                       #内部调用隐藏方法二
#
#     def _info2(self):          #私有方法
#         print('这是私有方法')
#
#
# mu = student()
# mu.info1()
# mu._info2()
# mu._student__info()

########################################################################


############# 继承 ################
##定义：让类与类之间转变为父子关系，子类默认继承父类的属性和方法
#单继承：A继承B
#多重继承：A继承B，B继承C，则A拥有B、C的属性和方法，注意并非多继承！！！
#语法：class 类名(父类名):
class student:                                       #父类
    age = 20            #类属性
    __name = 'aaa'      #隐藏属性
    _weight = 150       #私有属性

    def hobby(self):
        print('I love shopping!')

    def grade(self):
        print('I am %d.' % self.age)


class boy(student):                                  #子类
    pass           #用于占位。若无pass，则类后需要一段缩进代码块，否则报错：
                   # IndentationError: expected an indented block after class definition on line 185
    # None         #与pass作用一样，用于占位

# su = boy()
# su.hobby()

#方法的重写——在子类中重写与父类同名的方法
# ##对父类功能进行扩展
class girl(student):
    def hobby(self):
        #传统方法：
        # student.hobby(self)         #父类方法

        #方法二：super().方法名()      其中super()作用为实例化，等价于 实例名 = 类名()。
        # super是特殊的类，super()是采用super类实例化的对象，可以调用父类中的方法
        # super().hobby()

        #方法三：super(子类名,self).方法名()             本质为方法二的简写
        super(girl, self).hobby()

        print('I love sleeping!')   #子类拓展方法



# su = girl()
# su.hobby()     #I love sleeping!      子类重写方法后优先用子类方法


#########################################################################################

####新式类写法
# class A(object):   新式类继承了object(父类)，或者说object类的子类都是新式类；
# 注意：object类是python为所有对象提供的基类（顶级父类），提供了一些内置属性方法，可用dir()查看
# python所有的类都继承object类


####多继承——子类可以拥有多个父类并继承所有父类的属性和方法
class Father(object):                    #父类一
    def money(self):
        print('财产要被继承！')

class Mother(object):                    #父类二
    def apperance(self):
        print('美貌要被继承！')
    def money(self):                     #若多个父类里存在同名属性或方法，则按照子类son(Father, Mother)就近原则，优先调用Father
        print('100w要被继承！')

class son(Father, Mother):               #子类
    pass

# jack = son()
# jack.apperance()
# jack.money()
#
# #注意：#若多个父类里存在同名属性或方法，则按照子类son(Father, Mother)就近原则，优先调用Father；若子类自身就有的方法与父类同名，则子类优先
# # 可以使用内置方法__mro__查看子类继承的父类方法顺序
# print(son.__mro__)  #(<class '__main__.son'>, <class '__main__.Father'>, <class '__main__.Mother'>, <class 'object'>)


###多态——同名方法多个输出结果
class Animal(object):
    """父类一"""
    def eat(self):
        print('吃饭！！！')

class Dog(Animal):
    """子类一：Dog"""
    def eat(self):
        print('狗粮！')


class Cat(Animal):
    """子类二：Cat"""
    def eat(self):
        print('老鼠！')

##多态性——一种调用方式，不同的结果（一个接口，多种实现）

def test(obj):
    obj.eat()
#
# ani = Animal()
# dog = Dog()
# cat = Cat()
#
# test(ani)
# test(dog)
# test(cat)


###静态方法——与类无关，可被转化为函数使用
#使用@staticmethod来进行修饰，静态方法没有self、cls参数限制
#语法
# class 类名：
#     @staticmethod
#     def 方法名(形参):
#         方法体
#调用格式
# 类名.方法名(实参)
# 对象名.方法名(实参)

# class People(object):
#     @staticmethod    #静态方法
#     def study():
#         print('人类爱学习')

# People.study()         #人类爱学习
#
# wang = People()
# wang.study()           #人类爱学习


###类方法——内部可以访问类属性或调用其他类方法
#使用装饰器@classmethod来标识类方法，其第一个参数必须是类对象，一般以cls作为第一参数
##语法
# class 类名：
#     @classmethod
#     def 方法名(cls,形参):
#         方法体

class Person(object):
    name = 'aaa'

    @classmethod    #类方法
    def study(cls):
        print('cls:',cls)          #cls: <class '__main__.Person'>
        print('人类爱学习')
        print(cls.name)            #aaa

Person.study()





























