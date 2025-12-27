f=open("liczby.txt").read()
l=f.split("\n")
print(l)

def NWD_m(a,b):
    while b!=0:
        pom=a
        a=b
        b=pom%b
    return a

def z4A2(l):
    a=0
    b=0
    c=0
    for i in l:
        g = i.split()
        g[0], g[1], g[2] = int(g[0]), int(g[1]), int(g[2])
        b=NWD_m(g[0],g[1])
        b=NWD_m(b,g[2])
        a+=b
    return a
print(z4A2(l))