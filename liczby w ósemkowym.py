f=open("dane.txt").read()
l=f.split('\n')
print(l)

def horner(x):
    h=0
    for i in x:
        if ord(i)<65:
            h=h*8+int(i)
        else:
            h=h*8+ord(i)-55
    return h


g=[]
for i in l:
    a=horner(i)
    g.append(str(a))
print(g)



def zad1(l):
    ile=0
    for i in l:
        if i[0]==i[-1]:
            ile+=1
    return ile
print(zad1(l))
print(zad1(g))



def zad3(l):
    ile=0
    for j in l:
        a=len(j)
        for i in range(a-1):
            if int(j[i])==int(j[i+1]):
                ile+=1
    return ile
print(zad3(l))

