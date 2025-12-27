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
l=0
x=int(input())
p=2
g=(z10_dowolny(x,p))
l=g.count("1")
print(x,z10_dowolny(x,p),l)
print(g)