f=open("dane.txt").read()
l=f.split("\n")
print(l)


def zad1(l):
    k=0
    m=0
    for i in range(1000):
        a=l[i]
        if int(a[-2])%2==0:
            k+=1
        else:
            m+=1
    return k,m
print("kobieta,menżczyzna",zad1(l))



def zad2(l):
    lis=0
    for i in range(1000):
        a=l[i]
        b=a[3]+a[4]
        if int(b)==31 or int(b)==11:
            lis+=1
    return lis

print("listopad",zad2(l))



def zad3(l):
    for i in range(1000):
        a=l[i]
        b=1*int(a[0])+3*int(a[1])+7*int(a[2])+9*int(a[3])+1*int(a[4])+3*int(a[5])+7*int(a[6])+9*int(a[7])+1*int(a[8])+3*int(a[9])+int(a[10])
        if b%10!=0:
            print(l[i])
    return ""
print(zad3(l))