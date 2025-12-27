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
##注意：类属性属于类中公用，不同实例对象均可调用；而实例属性为特定对象私有，其他对象或类都无法调用 ！！


##构造函数__init__()
#作用：用于属性初始化或者赋值操作，类中实例化对象时自动启动

class info:
    #类属性
    #age = 18
    #height = 180
    #weight = 150
    def __init__(self,name,age):           #初始化自动运行
        print('进行属性初始化！！！')
        #实例属性
        self.name = name
        self.age = age
        self.level = 3

    def player(self):
        print(f'{self.name} 的游戏等级为 {self.level} 级！！！')

    def login(self):
        print(f'{self.name} 的年龄是{self.age}')

zh = info('ss',22)
zh.player()
zh.login()















