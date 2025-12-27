f=open("liczby.txt").read()
l=f.split("\n")

a=0
b=0
c=0
d=0
e=0
f=0
g=0
h=0
m=[]
for i in l:
    t=int(i)
    s=0
    while t>=10:
        r=1
        for o in str(t):
            r=r*int(o)
        t=r
        s=s+1
    if s==1:
        m.append(int(i))
        a=a+1
    if s==2:
        b=b+1
    if s==3:
        c=c+1
    if s==4:
        d=d+1
    if s==5:
        e=e+1
    if s==6:
        f=f+1
    if s==7:
        g=g+1
    if s==8:
        h=h+1

print(a)
print(b)
print(c)
print(d)
print(e)
print(f)
print(g)
print(h)
print(min(m))
print(max(m))
