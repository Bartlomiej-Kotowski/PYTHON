f=open("liczby1.txt").read()
l=f.split('\n')

g=[]
for i in l:
    i=int(i)
    g.append(i)
f=None
f=open("liczby2.txt").read()
h=f.split('\n')
d=[]
for i in h:
    i=int(i)
    d.append(i)
print(d)
def z10_dowolny(x,p):
    w=""
    while x>0:
        if x%p<10:
            w=str(x%p)+w
            #w=chr(x%p+48)+w
        else:
            w=chr(x%p+55)+w
        x=x//p
    return w


def horner(x,p):
    h=0
    for i in x:
        if ord(i)<65: #cyfra
            h=h*p+int(i)
            #h=h*+ord(i)-48
        else:
            h=h*p+ord(i)-55
    return h

def sześć(a):
    ile=0
    a=str(a)
    for i in a:
        if i=="6":
            ile+=1
    return ile
# ile1=0
# ile2=0
# for i in range(len(g)):
#     if g[i]==int(z10_dowolny(d[i],8)):
#         ile1+=1
#     if int(g[i])>int(z10_dowolny(d[i],8)):
#         ile2+=1
# print((ile1,ile2))
ile=0
ile8=0
for i in d:
    ile=sześć(i)+ile
    ile8=ile8+sześć(horner(i,8))
print(ile)
print(ile8)
