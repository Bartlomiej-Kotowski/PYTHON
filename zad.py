f=open("liczby.txt").read()
l=f.split("\n")
print(l)

def parzysta(a):
    if a%2==1:
        return False
    return True

def zad1(l):
    np=0
    for i in l:
        if parzysta(int(i))==False:
            np+=1
    return np
# print(zad1(l))

def suma(a):
    s=0
    while a>0:
        s=s+a%10
        a=a//10
    return s



def zad2(l):
    for i in l:
        if suma(int(i))==11:
            print(i)
    return ""


#
# print(zad2(l))


def pierwsza(a):
    if a<2:
        return False
    d=2
    while d*d<a:
        if a%d==0:
            return False
        d+=1
    return True

def zad3(l):
    for i in l:
        if pierwsza(int(i))--False and int(i)>=4000 and int(i)<=5000:
            print(i)
    return ""

print(zad3(l))