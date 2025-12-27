f=open("PARY_LICZB.TXT").read()
l=f.split("\n")
print(l)


def NWD_m(a,b):
    while b!=0:
        a,b=b,a%b
    return a


g=[]
c=0
for i in l:
    g=i.split(" ")
    a=int(g[0])
    b=int(g[1])
    if NWD_m(a,b)==1:
        c=c+1
        g=[]
    else:
        g=[]
        continue
print(c)