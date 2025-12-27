f=open("dzielniki.txt").read()
l=f.split("\n")
print(l)

def NWD_m(a,b):
    while b!=0:
        #a,b=b,a%b
        pom=a
        a=b
        b=pom%b
    return a

def zad3(l):
    a=0
    for i in l:
        for j in range(len(l)):
            if NWD_m(int(i),l[j])!=1 and a>int(i):
                break
            else


