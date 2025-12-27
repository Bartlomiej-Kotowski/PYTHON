f=open("dzielniki.txt").read()
l=f.split("\n")
print(l)


def dzielniki(n):
    d=1
    l=[]
    while d<=n:
        if n%d==0:
            l.append(d)
        d+=1

    return l
print(dzielniki(100))
# for i in l:
#     a=dzielniki(int(i))
#     if len(a)==18:
#         print(i,a)