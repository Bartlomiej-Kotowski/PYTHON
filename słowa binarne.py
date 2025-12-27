f=open("slowa.txt").read()
l=f.split("\n")
def zera(l):
    zera=0
    for i in l:
        if i=="0":
            zera+=1
    return zera

def jeden(l):
    jedynki=0
    for i in l:
        if i=="1":
            jedynki+=1
    return jedynki

def zad1(l):
    ile=0
    for i in l:
        if zera(i)>jeden(i):
            ile+=1
    return ile

def zad2(l):
    ile=0
    for i in l:
        if i[0]=="0" and i[-1]=="1":
            a=i.index("1")
            w2=i[a::]
            if "0" not in w2:
                ile+=1
    return ile



def najd(i):
    max=0
    while "1" in i:
        a=i[:i.index("1"):]
        i=i[i.index("1")+1:]
        if zera(a)>max:
            max=zera(a)
    if zera(i) > max:
        max = zera(i)
    return max

def zad3(l):
    max=0
    for i in l:
        a=najd(i)
        if max<a:
            max=a
    for i in l:
        if najd(i)==max:
            print(i)
    return max
print(zad3(l))