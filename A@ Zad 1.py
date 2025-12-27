f=open("liczby.txt").read()
l=f.split("\n")
print(l)

def czynniki_2(n):
    g=[]
    d=3
    if n%2==0:
        return g
    while n>1:
        while n%d==0:
            if d not in g:
                g.append(d)
                if len(g)==4:
                    g=[]
                    return g
            n=n//d
        d+=1
    return g


for i in l:
    k=0
    a=czynniki_2(int(i))
    if len(a)>0:
        k=k+1
    else:
        continue
print(k)