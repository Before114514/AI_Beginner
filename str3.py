################  多线程  ############
## 1、基本概念
### 1.1 线程与进程
##进程：操作系统进行资源分配的基本单位，每打开一个程序至少就会有一个进程。
# 线程：cpu调度的基本单位，每一个进程都至少会有一个线程
##总结：一个进程默认有一个线程，进程里可以创建多个线程，即线程依附于进程，没有进程就没有线程


### 1.2 多线程——多任务处理
#语法：
#导入线程模块
#import threading

#Thread线程类参数
#target:执行的任务名
#args:以元组形式给任务传参
#kwargs:以字典形式给任务传参



import threading
import time         #时间模块，用于设置延时

def sing(n1):
    print(f'{n1}在唱歌')
    time.sleep(2)   #延时2s
    print(f'{n1}继续唱歌')

def dance(n2):
    print(f'{n2}在跳舞')
    time.sleep(2)   #延时2s
    print(f'{n2}继续跳舞')

#主程序入口：
if __name__ == '__main__':
    #1、创建子线程
    t1 = threading.Thread(target=sing, args=('Jack',))
    t2 = threading.Thread(target=dance, args=('Rose',))
    print(t1)                                     #<Thread(Thread-1 (sing), initial)>


    #3、守护线程，又名后台线程，必须放在start()之前，即主线程结束，子线程也会随之结束。
    # 主线程为非守护线程，非守护线程结束会强制结束守护线程
    t1.daemon = True              #默认daemon是false
    t2.daemon = True


    #2、开启子线程
    t1.start()
    t2.start()


    #4、阻塞主线程join()——暂停主线程，即子线程执行完毕后才继续执行主线程，必须放在start()后
    t1.join()
    t2.join()

    #5、获取线程名字
    print(t1.name)               #Thread-1 (sing)
    print(t2.name)               #Thread-2 (dance)
    #6、更改线程名
    t1.name = '线程一'
    t2.name = '线程二'
    print(t1.name)              #线程一
    print(t2.name)              #线程二
    #主线程结尾
    print('The show is ending!')






