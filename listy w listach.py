from random import randrange
z=[]
for j in range(10):
    m=[]
    for j in range(10):
        l=[randrange(1,10) for i in range(1)]
        m.append(l)
    z.append(m)
print(z)
for i in z:
    print(i)