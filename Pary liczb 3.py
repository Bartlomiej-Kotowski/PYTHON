f=open("PARY_LICZB.TXT").read()
l=f.split("\n")
print(l)
g=[]
c=0
v=0
x=0
for i in l:
    g=i.split(" ")
    a=g[0]
    b=g[1]
    for j in range(len(a)):
        v=v+int(a[j])
    for k in range(len(b)):
        x=x+int(b[k])
    if x==v:
        c=c+1
    else:
        continue
    g=[]
    v=0
    x=0
print(c)
