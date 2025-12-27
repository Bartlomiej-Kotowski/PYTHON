f=open("liczby1.txt").read()
l=f.split('\n')

g=[]
for i in l:
    i=int(i)
    g.append(i)

def z10_dowolny(x,p):
    w=""
    while x>0:
        if x%p<10:
            w=str(x%p)+w
            #w=chr(x%p+48)+w
        else:
            w=chr(x%p+55)+w
        x=x//p
    return w

print(z10_dowolny(min(g),8))
print(z10_dowolny(max(g),8))
ile=0
max=0
a=None
for i in range(999):
    if g[i]<=g[i+1]:
        ile+=1
        if max<ile:
            max=ile
            a=g[i-ile]
    else:
        ile=0
print(a,max)
