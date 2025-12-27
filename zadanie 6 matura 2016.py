f=open("dane4.txt").read()
l=f.split("\n")

print(l)

def sito():
    t=[0]*30005
    t[0]=1
    t[1]=1
    d=2
    while d*d<=30005:
        if t[d]==0:
            for i in range(d*d,30005,d):
                t[i]=1
        d+=1
    return t

def zad6_a(l):
    g=[]
    for i in l:
        g.append(int(i))
    ile=0
    s=sito()
    for j in g:
        if s[j]==0:
            ile+=1
    return ile
print(zad6_a(l))



def zad6_b(l):
    g=[]
    for i in l:
        g.append(int(i))
    min=1000000000000000000000000000000000000000000000000000000000000000000
    max=0
    s=sito()
    for j in g:
        if s[j]==0:
            if j<min:
                min=j
            if j>max:
                max=j
    return min,max
print(zad6_b(l))


def zad6_c(l):
    g=[]
    for i in l:
        g.append(int(i))
    ile=0
    s=sito()
    for j in range(len(g)):
        if s[g[j]]==0 and s[g[j+1]]==0:
            if g[j]-2==g[j+1] or g[j]+2==g[j+1]:
                ile+=1
                print(g[j],g[j+1])
    return ile
print(zad6_c(l))