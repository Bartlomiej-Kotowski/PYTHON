f=open("tj.txt").read()
l=f.split("\n")
print(l)
f=open("klucze1.txt").read()
g=f.split("\n")
print(g)

a=['0','A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
for i in range(len(l)):
    s=[]
    for j in range(len(l[i])):
        li=ord(l[i][j])+a.index(g[i][j%len(g[i])])
        if li>90:
            li=li-26
        s.append(chr(li))
    print("".join(s),end=" ")