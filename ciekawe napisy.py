f=open("NAPIS.TXT").read()
l=f.split('\n')
print(l)

g=[0]*100000
g[0]=1
g[1]=1
d=2
while d*d<=100000:
    if g[d]==0:
        for i in range(d*d,len(g),d):
            g[i]=1
    d+=1

def zad1(l,g):
    ile=0
    s=0
    for i in l:
        for j in i:
            s=ord(j)+s
        if g[s]==0:
            ile+=1
        s=0
    return ile
print(zad1(l,g))


def zad2(l):
    k=[]
    for i in l:
        d=True
        for j in range(len(i)-1):
            if ord(i[j])>=ord(i[j+1]):
                d=False
                break
        if d:
            k.append(i)
    return k
print(zad2(l))



