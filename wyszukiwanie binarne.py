l=[1,3,7,9,11,13,19,21]
n=int(input())
p=0
k=len(l)

def rek(p,k,n,l):
    if p>k:
        return False
    sr = (p + k) // 2
    if l[sr]==n:
        return True
    if l[sr]<n:
        return rek(sr+1,k,n)
    else:
        return rek(p,sr-1,n,l)
print(rek(p,k,n,l))
l=[1,3,7,9,11,13,19,21]
n=int(input())
def iter(l,n):
    p=0
    k=len(l)-1
    while p<=k:
        sr = (p + k) // 2
        if l[sr]==n:
            return True
        if l[sr]<n:
            p=sr+1
        else:
            k=sr-1
    return False
print(iter(l,n))