f=open("anagram.txt").read()
l=f.split("\n")
a=[]
b=[]
c=[]
d=[]
e=[]
for i in l:
    q,w,r,t,y=i.split(" ")
    a.append(q)
    b.append(w)
    c.append(r)
    d.append(t)
    e.append(y)
print(a)


def ile_razem(a,b,c,d,e,l):
    ile=0
    for i in range(len(a)):
        g=len(a[i])
        if len(b[i])==g:
            if len(c[i])==g:
                if len(d[i])==g:
                    if len(e[i])==g:
                        print(l[i])
                        ile+=1
                    continue
                continue
            continue
        continue
    return  ile
print(ile_razem(a,b,c,d,e,l))

def czy_anagram(a,b):
    g=[]
    h=[]
    for i in a:
        g.append(i)
    for i in b:
        h.append(i)
    if a!=b:
        if len(a)==len(b):
            for i in g:
                if i in h:
                    h.remove(i)
                else:
                    return False
        else:
            return False
    else:
        return False
    return True


def anagram(a,b,c,d,e,l):
    ile=0
    for i in range(len(a)):
        if czy_anagram(a[i],b[i])==True:
            if czy_anagram(a[i], c[i]) == True:
                if czy_anagram(a[i], d[i]) == True:
                    if czy_anagram(a[i], e[i]) == True:
                        print(l[i])
                        ile+=1
    return ile
print(anagram(a,b,c,d,e,l))