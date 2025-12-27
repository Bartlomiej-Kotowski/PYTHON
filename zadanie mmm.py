i=int(input())
a=[2,4,7,4,6,9,8,6,2,8,11,6]
def F(i):
    n=len(a)
    while i==n:
        return n
    else:
        j=(i+1)
        if a[i]<a[j]:
            return i
        else:
            return j