f=open("PARY_LICZB.TXT").read()
l=f.split("\n")
print(l)
g=[]
c=0
for i in l:
    g=i.split(" ")
    a=int(g[0])
    b=int(g[1])
    if a%b==0 or b%a==0:
        c=c+1
        g=[]
    else:
        g=[]
        continue
print(c)