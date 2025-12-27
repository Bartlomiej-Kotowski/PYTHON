f=open("liczby.txt").read()
l=f.split("\n")
print(l)

def pierwsza_optymalne(n):
    if n<2:
        return False
    d=2
    while d*d<=n:
        if n%d==0:
            return False
        d+=1
    return True

def zad2(l):
    b=0
    for i in l:
        for j in i:
            b=b+int(j)
        if b==11:
            print(i)
        b=0
print(zad2(l))

def zad3(l):
    a=[]
    for i in l:
        if int(i)>4000 and int(i)<5000:
            if pierwsza_optymalne(int(i))==True:
                print(int(i))
            else:
                continue

print(zad3(l))



