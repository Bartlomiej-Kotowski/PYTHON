f=open("ciagi.txt").read()
l=f.split("\n")

def zad1(l):
    ile=0
    for i in l:
        if len(i)%2==0:
            a=len(i)//2
            w=i[a:]
            d=i[:a]
            if d==w:
                ile=ile+1
    return ile
print(zad1(l))


def zad2(l):
    ile = 0
    for i in l:
        if "11" not in i:
            ile = ile + 1
    return ile
print(zad2(l))


def zad3(l):
    p=0
    czw=[]
    for i in l:
        i=int(i)
        if i%2==0:
            p+=1
        if i%4==0:
            czw.append(i)
    return p,min(czw),len(czw)
print(zad3(l))

