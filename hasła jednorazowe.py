f=open("slowa.txt").read()
l=f.split("\n")


min=100000000000000
max=0
for i in l:
    if len(i)>max:
        max=len(i)
    if len(i)<min:
        min=len(i)

g=[]
for i in l:
    w=i[::-1]
    g.append(w)
    if len(i)==min:
        print(min,i)
    if len(i)==max:
        print(max,i)

def czy_palindrom(a):
    a1=a[::-1]
    if a==a1:
        return True
    else:
        return False
d=[]
for j in l:
    for i in range(len(j),0,-1):
        if czy_palindrom(j[:i])==True:
            w1=j[:i]
            w2=j[i:]
            a=w2[::-1]+w1+w2
            break
    d.append(a)
min =100000000000000000000000000000000000000000000000
max=0
s=0
for i in d:
    if len(i)==12:
        print(i)
    if len(i)>max:
        max=len(i)
    if len(i)<min:
        min=len(i)
    s=s+len(i)

for i in d:
    if len(i)==min:
        print(min,i)
    if len(i)==max:
        print(max,i)
print(s)