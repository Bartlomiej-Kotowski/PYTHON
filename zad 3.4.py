f=open("liczby_przyklad.txt").read()
g=f.split("\n")
print(g)
def z10_dowolny(x,p):
    w=""
    while x>0:
        if x%p<10:
            w=str(x%p)+w
        else:
            w=chr(x%p+55)+w
        x=x//p
    return w
p=16
l=[]
for i in g:
    i=int(i)
    x=i
    l.append(z10_dowolny(x,p))
print(l)
jeden=0
dwa=0
trzy=0
cztery=0
piec=0
szesc=0
siedem=0
osiem=0
dziewiec=0
A=0
B=0
C=0
D=0
E=0
F=0
for i in l:
    for j in i:
        if j=="1":
            jeden=jeden+1
        elif j=="2":
            dwa=dwa+1
        elif j=="3":
            trzy=trzy+1
        elif j=="4":
            cztery=cztery+1
        elif j=="5":
            piec=piec+1
        elif j=="6":
            szesc=szesc+1
        elif j=="7":
            siedem=siedem+1
        elif j=="8":
            osiem=osiem+1
        elif j=="9":
            dziewiec=dziewiec+1
        elif j=="A":
            A=A+1
        elif j=="B":
            B=B+1
        elif j=="C":
            C=C+1
        elif j=="D":
            D=D+1
        elif j=="E":
            E=E+1
        elif j=="F":
            F=F+1

print("1:",jeden)
print("2:",dwa)
print("3:",trzy)
print("4:",cztery)
print("5:",piec)
print("6:",szesc)
print("7:",siedem)
print("8:",osiem)
print("9:",dziewiec)
print("A:",A)
print("B:",B)
print("C:",C)
print("D:",D)
print("E:",E)
print("F:",F)