s=float(input())
p=2
l=0
def zamiana(s,p):
    w=""
    while s>0:
        if s%p<10:
            w=str(s%p)+w
            # w=chr(x%p+48)+w
        else:
            w=chr(s%p+55)+w
        s//=p
    return w
def d(s,p):
    c=int(s)
    w=zamiana(c,p)+","
    rz=s-c
    ile=0
    while rz>0 and ile<4:
        rz=rz*p
        if int(rz)<10:
            w+=chr(int(rz)+48)
        else:
            w += chr(int(rz)+55)
        rz=rz-int(rz)
        ile+=1
    return w
a=str(d(s,p))
print(a)
for i in a:
    if i == "1":
        l=l+1
    else:
        continue
print(l)