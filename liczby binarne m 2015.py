f=open("liczby.txt").read()
l=f.split("\n")
print(l)


def zad1(l):
    ile=0
    zer=0
    jed=0
    for j in l:
        for i in j:
            if i=="1":
                jed+=1
            else:
                zer+=1
        if zer>jed:
            ile+=1
        zer=0
        jed=0
    return ile
print(zad1(l))


def horner(x,p):
    h=0
    for i in x:
        if ord(i)<65: #cyfra
            h=h*p+int(i)
            #h=h*+ord(i)-48
        else:
            h=h*p+ord(i)-55
    return h
g=[]
p=2
for i in l:
    g.append(horner(i,p))
print(g)

def zad2(g):
    osiem=0
    dwa=0
    for i in g:
        i=int(i)
        if i%2==0:
            dwa+=1
        if i%8==0:
            osiem+=1
    return osiem,dwa

def zad3(g):
    min=100000000000000000000000000000000000000000000000000000000000000000000000000000000000
    max=0
    for i in g:
        i=int(i)
        if i>max:
            max=i
        if i<min:
            min=i
    return max,g.index(max),min,g.index(min)
print(zad3(g))
print(l[924],924)
print(l[858],858)

