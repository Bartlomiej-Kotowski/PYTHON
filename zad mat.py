a=int(input())
b=int(input())

def dzielniki_n(a):
    d=1
    s=0
    ile=0
    while d<=a:
        if a%d==0:
            print(d,end=" ")
            s=s+d
            ile+=1
        d+=1
    return s,ile


def dzielniki_o(a):
    d=2
    ile=0
    s=0
    while d*d<=a:
        if a%d==0:
            if d*d==a:
                print(d,end=" ")
                s=s+d
                ile+=1
            else:
                s=s+d+a//d
                ile+=2
                print(d,a//d)
        d+=1
        return ile,s

def odwracanie(a):
    l=0
    while a>0:
        l=l*10+a%10
        a=a//10
    return l


def bez_zmian(a):
    l=0
    poz=1
    while a>0:
        l=l+a%10*poz
        a=a//10
        poz=poz*10
    return l

def NWD_ode(a,b):
    while a!=b:
        if a>b:
            a-=b
        else:
            b-=a
    return a

def NWD_ode_r(a,b):
    while a!=b:
        if a>b:
            NWD_ode_r(a-b,b)
        else:
            NWD_ode_r(b-a,a)
        return a

def NWD_mod(a,b):
    while b!=0:
        pom=a%b
        a=b
        b=pom
    return a

def NWD_mod_r(a,b):
    while b==0:
        return a
    else:
        return NWD_mod_r(b,a%b)

def NWW(a,b):
    return (a*b)/NWD(a,b)

def pierwsza(a):
    if a<2:
        return False
    d=2
    while d*d<=a:
        if a%d==0:
            return False
        d+=1
    return True

def sito(n):
    l=(n+1)*[True]
    l[0]=False
    l[1]=False
    d=2
    while d*d<=n:
        if l[d]==True:
            for i in range(d*d,n+1,d):
                l[i]=False
        d+=1
    return l


def sito_(n):
 l=(n+1)*[0]
 l[0]=1
 l[1]=1
 d=2
 while d*d<=n:
     if l[d]==0:
         for i in range(d*d,n+1,d):
             l[i]=1
     d+=1
     return l

def czynniki(a):
    d=2
    while a>1:
        if a%d==0:
            print(d,end=" ")
            a=a//d
        else:
            d+=1

def czynniki2(a):
    d=2
    while a>1:
        while a%d==0:
            print(d,end=" ")
        else:
            d+=1

def ile_czynników(a):
    d=2
    ile=0
    while a>2:
        if a%d==0:
            ile+=1
            a=a//d
        else:
            if ile>0:
                print(d,ile)
            d+=1
            ile=0


def ile_czynników1(a):
    d=2
    ile=0
    while a>2:
        while a%d==0:
            ile+=1
            a=a//d
        if ile>0:
            print(d,ile)
        d+=1
        ile=0

print(ile_czynników(a))