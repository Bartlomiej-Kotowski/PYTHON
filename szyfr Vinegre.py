Alfabet=["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
f=open("dokad.txt").read()

l=f.replace(" ","")
k="LUBIMYCZYTAC"
dk=len(l)//len(k)
mk=len(l)%len(k)
odp=dk
k2=k[:mk]
klucz=""
if k2 != "":
    odp+=1
print(odp)
for i in range(dk):
    klucz=klucz+k
klucz=klucz+k2
d=""
def szyfruj_vig(t, k):
    z=""
    DK=len(k)
    i=0
    for c in t:
        if c.isalpha():
            p=ord(k[i%DK])-ord('A')
            z+=chr((ord(c)-ord('A')+p) % 26 + ord('A'))
            i+=1
        else:
            z+=c
    return z
print(szyfruj_vig(f,klucz))
def odszyfruj_vig(t, k):
    w=""
    DK=len(k)
    i=0
    for c in t:
        if c.isalpha():
            p = ord(k[i % DK])-ord('A')
            litera=chr((ord(c)-ord('A')-p)%26+ord('A'))
            w+=litera
            i+=1
        else:
            w+=c
    return w
g=open("szyfr.txt").read()
d=g.split("\n")
dg=d[0]
gd=d[1]
print(odszyfruj_vig(dg,gd))