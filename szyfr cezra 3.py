f=open("dane_6_3.txt").read()
d=f.split("\n")
g=[]
h=[]

for i in d:
    a,b=i.split(" ")
    g.append(a)
    h.append(b)
print(d,g,h)

def klucz(g,h):
    a=ord(g[0])
    b=ord(h[0])
    if a<=b:
        k=b-a
    else:
        k=26-(a-b)
    k=k%26
    return k

def szyfruj_cezar(s,k):
    k=int(k)
    w=""
    k=k%26
    for i in s:
        if ord(i)+k<=90:
            w+=chr(ord(i)+k)
        else:
            w+=chr(ord(i)+k-26)
    return w



for i in range(3000):
    a=g[i]
    ile=0
    b=h[i]
    k=klucz(a,b)
    if szyfruj_cezar(a,k)==b:
        ile+=1
print(ile)