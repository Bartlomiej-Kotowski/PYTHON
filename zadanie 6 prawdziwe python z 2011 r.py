f=open("liczby.txt").read()
l=f.split("\n")
print(l)

def horner(x):
    h=0
    for i in x:
        if ord(i)<65: #cyfra
            h=h*2+int(i)
            #h=h*+ord(i)-48
        else:
            h=h*2+ord(i)-55
    return h
g=[]
for i in l:
    g.append(horner(i))
print(g)

def zadA(l):
    max=0
    s=0
    for i in l:
        if i%2==0:
            s+=1
        if i>max:
            max=i
    return max,s
print(zadA(g))

for i in range(1000):
    if g[i]==64502:
        print(i)
print(l[258],g[258])

def sum(a):
    s=0
    for i in a:
        if int(i)==1:
            s+=1
    return s
def suna9(l):
    for i in l:
        if len(i)==9:
            print(i,sum(i))
print(suna9(l))