X=[-3,5,2,-7,1,7,9,3,-6,5]
Y=[9,3,7,9,2,4,1,7,4,5]
c=0
z=0
d=[]
for i in range(len(X)):
    c=int(X[i])/int(Y[i])
    d.append(c)
    if c<z:
        XZ=X[i]
        YZ=Y[i]
        z=c
    else:
        continue
print("zad 1","(",XZ,",",YZ,")",z)
def sortbmin(d):
    for i in range(len(d)-1):
        for j in range(1,len(d)-i):
            if d[j-1]>d[j]:
                d[j-1],d[j]=d[j],d[j-1]
    return d
D=sortbmin(d)
w=[]
for j in range(len(X)):
    o=j
    i=j
    while D[o]!=X[i]/Y[i]:
        print("zad 2 (",X[i],",",Y[i],")")
        break
    else:
        i+=1
        continue
