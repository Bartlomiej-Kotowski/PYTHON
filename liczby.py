f=open("liczby.txt").read()
l=f.split("\n")

g=[1,3]
n=3
for i in range(15):
    n=3*n
    g.append(n)
print(g)


ile=0
for i in l:
    i=int(i)
    if i in g:
        ile+=1


print(ile)


s=[1,1]
n=1
for i in range(2,11):
    n=n*i
    s.append(n)
print(s)

def tekst(i):
    k=[]
    for j in range(len(i)):
        k.append(i[j])
    return k
ile=0
for i in l:

    n=0
    k=tekst(i)

    for j in k:
        j=int(j)
        n=n+s[j]
    if n in s:
        ile+=1
        n=0
print(ile)


def nwd(a, b):
    while b:
        a,b=b,a%b
    return a


m=0
s=0
d=0
n=len(l)

for i in range(n):
    i=int(i)
    c=int(l[i])
    t=1

    for j in range(i+1, n):
        c = nwd(c,int(l[j]))
        if c==1:
            break
        t+=1

        if t>m:
            m=t
            s=l[i]
            d=c

print(s,m,d)
