n=1000000
l=[0]*n
l[0]=1
l[1]=1
d=2
while d*d<=n:
    if l[d]==0:
        for i in range(d*d,n,d):
            l[i]=1
    d+=1

def superpierwsza(a):
    s=0
    if l[a]==0:
        while a>0:
            if l[a%10]==0 :
                s=s+a%10
                if l[bin(s)]==0:
                    print(bin(s))
                    a=a//10
                else:
                    return False
            else:
                return False
    else:
        return False
    return True
print(superpierwsza(3))