f=open("prostokaty.txt").read()
x=f.split("\n")
l=[]
g=[]
for i in x:
    a,b=i.split(" ")
    l.append(a)
    g.append(b)

def pole(a,b):
    return a*b

p=[]
for i in range(5000):
    a=pole(int(l[i]),int(g[i]))
    p.append(a)

def zad1(l,g):
    min=10000000000000000000000000000000000000000000000000000000000
    max=0
    for i in range(5000):
        a=pole(int(l[i]),int(g[i]))
        if a>max:
            max=a
        if a<min:
            min=a
    return min,max
print(p)
def zad2(l,g,p):
    naj=0
    max=0
    k=0
    for i in range(4999):
        if p[i]>p[i+1]:
            naj+=1
        else:
            if naj > max:
                max = naj
                k=i
            else:
                naj=0
    return l[k],g[k],max,k
print(zad2(l,g,p))




def NWd(a,b):
    while b!=0:
        pom=a%b
        a=b
        b=pom
    return a

print(NWd(100,10))
