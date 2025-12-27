f=open("słowa.txt").read()
l=f.split("\n")
print(l)


#zad 3
z=0
g=[]
for i in range(len(l)):
    a=0
    for j in l[i]:
        if j=="0":
            a+=1
        else:
            if a>z:
                z=a
            if a==z:
                z=a
            a=0
for k in l:
    if z*"0" in k:
        g.append(k)
print(g,z)
