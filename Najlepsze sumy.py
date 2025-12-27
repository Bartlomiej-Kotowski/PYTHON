f=open("dane5-1.txt").read()
g=f.split("\n")
l=[]
d=[]
for i in g:
    l.append(int(i))
    # d.append(int(i))
print(l)

def ile(l):
    s=l[0]
    d.append(s)
    for i in range(1,len(l)):
        s=s+l[i]
        d.append((s))

while l!=[]:
    ile(l)
    l.remove(l[0])
print(max(d))

max=0
for i in d:
    a=d.count(i)
    if a>max:
        print(a,max)
        max=a
        co=i
print(d)