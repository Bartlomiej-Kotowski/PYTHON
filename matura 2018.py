f=open("liczby.txt").read()
l=f.split("\n")
print(l)


def zad1():
    max=0
    for i in range(1000):
        if int(l[i])%2==0 and int(l[i])>max:
            max=int(l[i])
    return max
print(zad1())
def zad2():
    for i in range(1000):
        w=l[i]
        g=w[::-1]
        if w==g:
            print(l[i])
    return ""

def liczba(a):
    licz=0
    while a>0:
        b=a%10
        licz+=b
        a=a//10
    return licz

def zad3():
    lic=0
    for i in range(1000):
        c=int(l[i])
        b=(liczba(c))
        if b>30:
            print(l[i])
        lic=lic+b
    return lic
print(zad3(),"suma")
