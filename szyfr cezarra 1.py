f=open("dane_6_1.txt").read()
l=f.split("\n")
print(l)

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


for i in l:
    print(szyfruj_cezar(i,107))#1 zadanie