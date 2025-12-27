f=open("liczby.txt").read()
l=f.split("\n")
print(l)

def zad1(l):
    ile=0
    g=[]
    for i in l:
        i=int(i)
        for j in range(31,100):
            if j**2==i:
                ile+=1
                if len(g)==0:
                    k=i
                    g.append(1)
    return k,ile

def sito():
    l = [0] * 10000
    l[0] = 1
    l[1] = 1
    d = 2
    while d * d <= 100000:
        if l[d] == 0:
            for i in range(d * d,10000, d):
                l[i] = 1
        d += 1
    return l

print(sito())
def zad2(l):
    s=sito()
    ile=0
    for i in l:
        i=int(i)
        for j in range(10000):
            if s[j]==0 and i%j==0 and i>j :
                ile+=1
                continue
        if ile>=5:
            print(i)
        ile=0
    return " "


def najwieksza_z_cyfr(liczba):
    cyfry = [
        liczba // 1000,
        (liczba // 100) % 10,
        (liczba // 10) % 10,
        liczba % 10
    ]

    for i in range(len(cyfry)):
        for j in range(i + 1, len(cyfry)):
            if cyfry[i] < cyfry[j]:
                cyfry[i], cyfry[j] = cyfry[j], cyfry[i]

    najwieksza = 0
    for cyfra in cyfry:
        najwieksza = najwieksza * 10 + cyfra

    return najwieksza


def najmniejsza_z_cyfr(liczba):
    cyfry = [
        liczba // 1000,
        (liczba // 100) % 10,
        (liczba // 10) % 10,
        liczba % 10
    ]
    for i in range(len(cyfry)):
        for j in range(i + 1, len(cyfry)):
            if cyfry[i] > cyfry[j]:
                cyfry[i], cyfry[j] = cyfry[j], cyfry[i]
    najmniejsza = 0
    for cyfra in cyfry:
        najmniejsza = najmniejsza * 10 + cyfra

    return najmniejsza


g=[]
for i in l:
    i=int(i)
    g.append(najwieksza_z_cyfr(i)-najmniejsza_z_cyfr(i))

def zad3(l,g):
    min=0
    r=0
    max=0
    for i in range(2000):
        if int(l[i])>g[i]:
            min+=1
        elif int(l[i])==g[i]:
            r+=1
        else:
            max += 1

    return max,min,r
