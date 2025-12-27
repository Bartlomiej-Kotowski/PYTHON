def macie(n):
    a=1
    w=""
    while len(n)>a**2:
        a+=1
    for i in range(a**2-len(n)):
        n=n+"X"
    for k in range(a):
        for j in range(k,len(n),a):
            w=w+n[j]
    return w
n=input()
print(macie(n))
w=macie(n)
print(macie(w))