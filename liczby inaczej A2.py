f=open("liczby.txt").read()
l=f.split("\n")
print(l)


#1
a=0
for i in l:
    if i[-1]=="0":
        a=a+1
    else:
        continue
print(a)


#2
max=0
h=0
for j in l:
    w=str(j)
    for i in w:
        h=h*2+int(i)
    if h>max:
        m=int(w)
        max=h
        h=0
    else:
        h=0
print(max,m)


#3
x=0
h=0
z=0
for i in l:
    if len(i)==9:
        s=str(i)
        z=z+1
        for j in s:
            h=h*2+int(j)
        x=x+h
        h=0
print(z)
w=""
while x>0:
    if x%2<10:
        w=str(x%2)+w
    else:
        w=chr(x%2+55)+w
    x=x//2
print(w)


















