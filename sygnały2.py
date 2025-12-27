f=open("sygnaly.txt").read()
l=f.split("\n")

def policz(i):
    p=['Q','W','E','R','T','Y','U','I','O','P','A','S','D','F','G','H','J','K','L','Z','X','C','V','B','N','M']
    ile=0
    for j in i:
        if j in p:
            ile+=1
            p.remove(j)
    return ile

max=0
for i in l:
    if max<policz(i):
        max=policz(i)
print(max)

g=[]
for i in l:
    if policz(i)==max:
        g.append(i)
if len(g)>=2:
    print(g[0])
else:
    print(g[0])


