f=open("przedzialy.txt").read()
l=f.split("\n")
print(l)

def przedział(a):
    g=[]
    w=a[1:-1:]
    p,d=w.split(",")
    if a[0]=="(" and a[-1]==")":
        for i in range(int(p)+1,int(d)):
            g.append(i)
    elif a[0]=="<" and a[-1]==")":
        for i in range(int(p),int(d)):
            g.append(i)
    elif a[0]=="<" and a[-1]==">":
        for i in range(int(p),int(d)+1):
            g.append(i)
    elif a[0]=="(" and a[-1]==">":
        for i in range(int(p)+1,int(d)+1):
            g.append(i)
    return g,sum(g)

def przed(a):
    g=[]
    w=a[1:-1:]
    p,d=w.split(",")
    if a[0]=="(" and a[-1]==")":
        for i in range(int(p)+1,int(d)):
            g.append(i)
    elif a[0]=="<" and a[-1]==")":
        for i in range(int(p),int(d)):
            g.append(i)
    elif a[0]=="<" and a[-1]==">":
        for i in range(int(p),int(d)+1):
            g.append(i)
    elif a[0]=="(" and a[-1]==">":
        for i in range(int(p)+1,int(d)+1):
            g.append(i)
    return sum(g)
x=[]
for i in l:
    x.append(przed(i))
x.sort()


print(x)
def zad1(l):
    max=0
    ile=0
    k=[]
    for i in l:
        a=przedział(i)
        for j in a:
            if j%2!=0:
                ile+=1
        if max==ile:
            k.append(i)
            ile=0
        if max<ile:
            max=ile
            k=[]
            k.append(i)
            ile=0
        if ile<max:
            ile=0
    return k,max


o=(1000)*[True]

o[0]=False
o[1]=False
i=2
while i*i<=1000:
    if o[i]==True:
        for j in range(i*i,1000,i):
            o[j]=False
    i+=1



def zad2(l):
    max=0
    ile=0
    k=[]
    for i in l:
        a=przedział(i)
        for j in a:
            if o[j]==True:
                ile+=1
        if max==ile:
            k.append(i)
            ile=0
        if max<ile:
            max=ile
            k=[]
            k.append(i)
            ile=0
        if ile<max:
            ile=0
    return k,max 


