f=open("słowa.txt").read()
l=f.split("\n")
print(l)

#zad 1
zad1=0
for i in l:
    if i.count("0")>i.count("1"):
        zad1=zad1+1
    else:
        continue
print("zad 1",zad1)

#zad 2
zad2=0
z=0
for i in l:
    if i[0]=="0" and i[-1]=="1":
        jedynka = i[i.index("1"):]
        for i in jedynka:
            if i=="0":
                z=z+1
        if z==0:
            zad2=zad2+1
            z=0
        else:
            z=0
print("zad 2",zad2)

















