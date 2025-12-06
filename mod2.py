##此为模块测试二
print("这是模块测试二！（可公开）")
name = 'bbbb'


def func(a,b,*args):
    print(a,b)
    print(args,type(args))
    return a+b


if __name__ == '__main__':
    print("这是模块测试二！（不可公开）")
    print(name*2)




