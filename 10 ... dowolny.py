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
x=int(input())
p=int(input())
print(z10_dowolny(x,p))