######################      文件操作    ########################
### 打开文件 —— 读写操作 —— 关闭文件
#文件对象的方法
#1、open():创建一个file文件，默认以只读方式打开；
#2、read(n)：n表示从文件中读取的数据长度，无n或n为负值则默认全部读取文件内容；
#   readline()：一次只读取一行，方法执行完会把文件指针移到下一行准备再次读取，读取到末尾会返回空字符串'';
#   readlines()：按照行的方式一次性读取全部内容，以列表形式返回
#3、write()：将指定内容写入文件；
#4、close()：关闭文件


#文件属性
#文件名.name:返回要打开的文件的文件名，可以包含文件的具体路径；
#文件名.mode:返回文件的访问模式；文件名.closed:检测文件是否关闭，若关闭则返回True

############################################################################


#打开文件
# f = open("test.txt")        #
#
#
# #读取文件
# print(f.name)         #test.txt
# print(f.mode)         #r    read只读
# print(f.closed)       #False
#
# #关闭文件
# f.close()         #操作完文件及时关闭，避免占用内存，与open配套
# print(f.closed)      #True







# f = open("test.txt")


# print(f.name)
# print(f)            #<_io.TextIOWrapper name='test.txt' mode='r' encoding='cp936'>
# # print(f.read(-1))   #aaaaaaaaaaaaaaaaaaaaaa  12222  鍡峰椃鍡峰晩   中文读取需要指定编译器
# print(f.read(5))     #aaaaa 读取文件里5个字符长度的内容


# print(f.readline())  #aaaaaaaaaaaaaaaaa
#
# print(f.readline())  #12222


#循环读取一
# while True:                               #通过readline()单行读取方法 读取全部内容，注意readline读到末尾不会返回none
#     text = f.readline()
#     # if not text :                        #文件里的空行隐藏了回车换行符\n，并非空无一物
#     if text == "":                         #两种判断均可以
#        break
#     print(text)

#注意：False内涵除了布尔值之外，还包含了一系列空值：空字符串''、空列表[]、空元组（）、空字典{}以及数字0
#     因此以上这些假值前加上not就构成了true



#循环读取二
# for line in f:             ##aaaaaaaaaaaaaaaaaaaaaa  12222  鍡峰椃鍡峰晩
#     print(line)


# print(f.readlines())        #['aaaaaaaaaaaaaaaaaaaaaa\n', '12222\n', '\n', '鍡峰椃鍡峰晩']

# t = f.readlines()
# for line in t:
#     print(line)



# f.close()

################################################################




###文件访问模式
#1、r——只读模式，文件必须存在，否则报错
# f = open("test.txt","r")

#2、w——只写模式，文件若存在则先清空内容再写入，若文件不存在则创建新文件
# f = open("test01.txt","w")
# f.write('jdsakak')             #重新编辑就会被覆盖新内容
# f.close()



#3、+：表示可以同时读写文件，会影响文件读写效率；
# r+：可读写文件，文件不存在报错；
# w+：先写再读，文件若存在则先清空，不存在则创建新文件，值得注意的是写入数据后文件指针移到数据末尾(参考打字光标)，此时读取为空
# f = open("test01.txt","w+")
# print(f.read())
# f.write('ahdhagd')
# print(f.read())
# f.close()

#4、a: append缩写，追加模式，不会覆盖原数据，若文件不存在则创建，若存在则在原数据后添加新数据
# f = open("test01.txt","a")
# # print(f.read())
#
# f.write('\ntest is tiring!')
#
# f.close()


#5、文件定位操作 tell()、seek()，一般与w+模式配合使用
#tell():显示文件内指针当前位置；
#seek(offset,whence):移动文件读取指针到指定位置，
# 其中offset：偏移量，表示要移动的字节数；
# whence:起始位置，表示移动字节的参考位置，默认为0，即文件开头作为参考位置，1代表当前位置为参考位置，2代表结尾作为参考位置，
# seek(0,0)会把文件指针移至文件开头

# f = open("test01.txt","w+")
# f.write('hello world')                      #中间的空格也算字符数
#
# pos1 = f.tell()
# print('移动前文件指针所在位置：',pos1)         #默认文件指针在写入数据末尾
# print(f.read())                           #空
#
#
#
# f.seek(0,0)                                #将文件指针移至文件开头
# pos2 = f.tell()
# print('移动后文件指针所在位置：',pos2)
# print(f.read())                           #hello world
# f.close()





#with open:代码执行完系统自动调用f.close()
# with open("test01.txt","w+") as f:
#     f.write("hello world")
#     print(f.closed)               #False
# print(f.closed)                   #True





### 编码格式 encoding
#windows系统默认GBK，要手动改成UTF-8
# with open('test.txt', 'r',encoding='utf-8') as f:
#     print(f.read())


##利用rb模式（读取二进制）读取图片
#第一步：读取图片
# with open('C:\\Users\\12416\\Desktop\\工作\\报名照片_v2.jpg','rb') as file:
#     img = file.read()
#     print(img)
#
# #第二步：转存图片至指定文件夹                   利用wb模式（写入二进制)保存图片
# with open('E:\\py_library\\py_test1\\pict01.png','wb') as save_file:
#     save_file.write(img)


################################


###目录操作模块 os
#导入os模块
import os

#1、文件重命名  os.rename(旧名字,新名字)
# os.rename('pict01.png','pict02.png')

#2、删除文件   os.remove()
# os.remove('pict01.png')

#3、创建文件夹  os.mkdir()
# os.mkdir('din')

#4、删除文件夹  os.rmdir()
# os.rmdir('din')

#5、获取当前目录 os.getcwd()
# print(os.getcwd())                 #E:\py_library\py_test1

#6、获取目录列表 os.listdir()
# print(os.listdir())                #默认获取当前目录列表
print(os.listdir("../"))           #获取上一级目录列表
# print(os.listdir("C:\\Users\\12416\\Desktop\\工作"))   #获取指定文件夹目录







