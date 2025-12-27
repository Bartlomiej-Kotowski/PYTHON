a=int(input())

def pierwsza(a):
    if a<2:
        return False
    d=2
    while d*d<=a:
        if a%d==0:
            return False
        d+=1
    return True

def suma(a):
    s=0
    while a>0:
        s+=a%10
        a=a//10
    return s

def B(a):
    b=bin(a)
    g=b[2:]
    s=suma(int(g))
    return s

def zad1():
    ile=0
    for i in range(2,1000):
        s = suma(i)
        b = B(i)
        if pierwsza(i)==True and pierwsza(s) and pierwsza(b)==True:
            ile+=1
    return ile
def zad2():
    ile=0
    for i in range(100,10000):
        s=suma(i)
        if pierwsza(s)==True:
            ile+=1
    return ile
def zad3():
    sum=0
    for i in range(100,10000):
        sum=sum+B(i)
    if pierwsza(sum)==True:
            return True
    else:
            return  False

print(zad3())