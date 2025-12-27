f=open("liczby.txt").read()
l=f.split("\n")

g=[]
for i in l:
    g.append(int(i))


def czynniki(n):
    k=[]
    d=2
    while n>1:
        while n%d==0:
            k.append(d)
            n=n//d
        d+=1
    return k

#zad1
# ile=0
# for i in g:
#     if i%2==0:
#         continue
#     else:
#         p=[]
#         o=czynniki(i)
#         print(o)
#         for j in o:
#             if j not in p:
#                 p.append(j)
#                 if len(p)==4:
#                     break
#         if len(p) == 3:
#             ile+=1
# print(ile)


#zad 2
# def czy_palindrom(a):
#     a=str(a)
#     if a[::-1]==a:
#         return True
#     else:
#         return False
# def odwracanie(a):
#     a=str(a)
#     w=a[::-1]
#     return int(w)
# ile=0
# for i in g:
#     a=i+int(i)
#     if czy_palindrom(a)==True:
#         ile+=1
# print(ile)

#zad 3
def mnożenie(a):
    w=1
    while a>0:
        s=a%10
        a=a//10
        w=w*s
    return w

ile1=0
ile2=0
ile3=0
ile4=0
ile5=0
ile6=0
ile7=0
ile8=0
max=0
min=10000000000000000000000000000000000000000000000000
for i in g:
    ile=0
    a=i
    if i==i%10:
        continue
    else:
        while i>=10:
            i=mnożenie(i)
            ile+=1
        if ile==1:
            ile1+=1
            if a<min:
                min=a
            if a>max:
                max=a
        if ile==2:
            ile2+=1
        if ile==3:
            ile3+=1
        if ile==4:
            ile4+=1
        if ile==5:
            ile5+=1
        if ile==6:
            ile6+=1
        if ile==7:
            ile7+=1
        if ile==8:
            ile8+=1
print(ile1,ile2,ile3,ile4,ile5,ile6,ile7,ile8)

