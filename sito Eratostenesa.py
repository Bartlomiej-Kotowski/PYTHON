n=int(input("podaj zakres "))
l=[0]*n
l[0]=1
l[1]=1
d=2
while d*d<=n:
    if l[d]==0:
        for i in range(d*d,len(l),d):
            l[i]=1
    d+=1
for i in range(len(l)):
    if l[i]==0:
        print(i, end=" ")