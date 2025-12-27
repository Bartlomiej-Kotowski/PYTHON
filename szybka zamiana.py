a=str(input())
p=int(input())
if  p==4  or p==16:
    for i in range(4):
        if len(a)%4!=0:
            a="0"+a
if p==8:
    for i in range(3):
        if len(a)%3!=0:
            a="0"+a
print(a)
w=""
if p==4:
    c=len(a)//2
    for j in range(c):
        lista = a[j*2:j*2+2]
        h = 0
        for i in lista:
            if ord(i)<65:
                h=h*2+int(i)
        w=w+str(h)
if p==8:
    c=len(a)//3
    for j in range(c):
        lista=a[j*3:j*3+3]
        h=0
        for i in lista:
            if ord(i) < 65:
                h=h*2+int(i)
        w=w+str(h)
if p==16:
    c=len(a)//4
    for j in range(c):
        lista=a[j*4:j*4+4]
        h=0
        for i in lista:
            if ord(i) < 65:
                h=h*2+int(i)
            if h>9:
                if h==10:
                    h="A"
                if h==11:
                    h="B"
                if h==12:
                    h="C"
                if h==13:
                    h="D"
                if h==14:
                    h="E"
                if h==15:
                    h="F"
        w=w+str(h)

print(w)