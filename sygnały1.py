f=open("sygnaly.txt").read()
l=f.split("\n")
print(l)
g=[]
for i in range(25):
    g.append(l[39+i*40])
print(g)
w=''
for i in g:
    w=w+i[9]
print(w)