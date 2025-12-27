f=open("dane_6_2.txt").read()
d=f.split("\n")
g=[]
h=[]

for i in d:
    a,b=i.split(" ")
    g.append(a)
    h.append(b)

def odszyfruj_cezar(s,k):
    w=""
    k=int(k)%26
    for i in s:
        if ord(i)-int(k) >=65:
            w+=chr(ord(i)-int(k))
        else:
            w+=chr(ord(i)-int(k)+26)
    return w

for i in range(3000):#2 zadanie
    s=g[i]
    k=h[i]
    if k=="":
        k=0
    a=odszyfruj_cezar(s,int(k))
    print(a)
