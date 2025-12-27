f=open("binarne.txt").read()
l=f.split("\n")
print(l)

#1
b=0
max=0
for i in l:
    a=len(i)
    a=a//2
    pocz=i[:a]
    end=i[a:]
    if pocz==end:
        b=b+1
        if max<a:
            max=a
            h=i
print(b,max*2,h)

#zad 2
licz=0
min=100000
k=0
z=0
for i in l:
    w=str(i)
    a=len(w)
    a=a//4
    for j in range(a):
        lista=w[j*4:j*4+4]
        if lista[0]=="1":
            if lista[1]=="1" or lista[2]=="1" or lista[2]=="1" and lista[1]=="1":
                k=k+1
                if min>=a:
                    min=a
    if k>=1:
        z=z+1
        k=0

print(z,min*4)

#zad 3
h=0
max=0
for i in l:
    w=str(i)
    if len(i)==16:
        for j in w:
            h=h*2+int(j)
        if h<=65535:
            if h>max:
                max=h
                h=0
                g=i
            else:
                h=0
        else:
            h=0
print(max,g)