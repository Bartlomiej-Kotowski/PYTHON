f=open("liczby.txt").read()
l=f.split("\n")
print(l)
h=0
for i in range(len(l)):
    a=l[i]
    g=a[::-1]
    z=str(int(a)+int(g))
    d=z[::-1]
    if d==z:
        h=h+1
print(h)

