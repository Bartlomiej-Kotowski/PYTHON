# f=open("dane_6_1.txt").read()
# l=f.split("\n")
# print(l)
# f=open("dane_6_2.txt").read()
# p=f.split("\n")
f=open("dane_6_3.txt").read()
d=f.split("\n")
g=[]
h=[]

for i in d:
    a,b=i.split(" ")
    g.append(a)
    h.append(b)
print(h)
# f=open("dane_6_3.txt").read()
# d=f.split("\n")


def odszyfruj_cezar(s,k):
    w=""
    k=k%26
    for i in s:
        if ord(i)-k >=65:
            w+=chr(ord(i)-k)
        else:
            w+=chr(ord(i)-k+26)
    return w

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

# for i in l:
#     print(szyfruj_cezar(i,107))#1 zadanie
# for i in range(3000):#2 zadanie
#     s=g[i]
#     k=h[i]
#     k=int(k)
#     a=odszyfruj_cezar(s,k)
#     print(a)

def czy(a,b):
    if ord(a[0])<ord(b[0]):
        k=ord(b[0])-ord(a[0])
    else:
        k=90-ord(a[0])+65-ord(b[0])
    return k
#zadanie 3
for i in range(3000):
    if szyfruj_cezar(g[i],czy(g[i],a[i]))==h[i]:
        print(False)
    else:
        print(True)