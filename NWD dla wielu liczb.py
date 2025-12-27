l=[5,25,115,3335,10]

def NWD_m(a,b):
    while b!=0:
        #a,b=b,a%b
        pom=a
        a=b
        b=pom%b
    return a
# a=int(input(":"))
# b=int(input(":"))
# print(NWD_m(a,b))
g=[]
for i in range(len(l)-1):
    if i==0:
        a=l[i]
        b=l[i+1]
        x=(NWD_m(a,b))
        g.append(x)
    else:
        for j in g:
            a=j
        b=l[i+1]
        x=NWD_m(a,b)
        g.append(x)
print(x)

