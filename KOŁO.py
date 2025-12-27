f=open("punkty.txt").read()
l=f.split("\n")
x=[]
y=[]
c=[]
d=[]
for i in l:
    a,b=i.split(' ')
    c.append(a)
    d.append(b)
for i in c:
    a=int(i)
    x.append(a)
for i in d:
    b=int(i)
    y.append(b)

r=200
a=200
b=200

def zad1(l,x,y,a,b,r):
    ile=[]
    p=0
    for i in range(len(l)):
        if (x[i]-a)*(x[i]-a) + (y[i]-b)*(y[i]-b) == r*r:
            ile.append(l[i])
        if (x[i] - a) * (x[i] - a) + (y[i] - b) * (y[i] - b) < r * r:
            p+=1
    return ile,p
print(zad1(l,x,y,a,b,r))
n=400*400
def zad2(x,y):
    P=400*400
    jed=0
    dwa=0
    trzy=0
    r=200
    for i in range(1000):
        if (x[i] - a) * (x[i] - a) + (y[i] - b) * (y[i] - b) <= r * r:
            jed+=1
    for i in range(5000):
        if (x[i] - a) * (x[i] - a) + (y[i] - b) * (y[i] - b) <= r * r:
            dwa+=1
    for i in range(10000):
        if (x[i] - a) * (x[i] - a) + (y[i] - b) * (y[i] - b) <= r * r:
            trzy+=1

    f=round((P*(jed/1000))/(r*r),4)
    k = round((P*(dwa / 5000))/(r*r),4)
    c = round((P*(trzy / 10000))/(r*r),4)

    return f,k,c
print(zad2(x,y))