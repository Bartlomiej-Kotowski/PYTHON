f=open("slowa.txt").read()
l=f.split("\n")
print(l)
def czy_palindrom(i):
    if i==i[::-1]:
        return True
    return False

def palindrom(l):
    g=[]
    for i in l:
        a=i[::-1]
        g.append(a)
    return g
def palindrom1(i):
    a=i[::-1]
    return a
print(palindrom(l))
def zad1(g):
    min=100000000000000000000000000000000000000000
    max=0
    MIN=""
    MAX=""
    for i in g:
        if len(i)>max:
            max=len(i)
        if len(i)<min:
            min=len(i)
    for i in g:
        if len(i)==max:
            MAX=i
        if len(i)==min:
            MIN=i
    return MIN,MAX

print(zad1(palindrom(l)))


def zad2(l):
    d=[]
    s=""
    for i in l:
        while len(i)>0:
            if czy_palindrom(palindrom1(i))==True:
                d.append(s+i+palindrom1(s))
                break
            else:
                s=s+i[-1]
                i=i[:len(i)-1]
        s=""
    return d
print(zad2(l))
