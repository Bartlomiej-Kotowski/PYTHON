f=open("pary.txt").read()
d=f.split("\n")
l=[]
g=[]
for i in d:
    a,b=i.split(" ")
    g.append(b)
    l.append(int(a))
print(l)

p=[0]*1001
p[0]=1
p[1]=1
d=2
while d*d<=1000:
    if p[d]==0:
        for i in range(d*d,len(p),d):
            p[i]=1
    d+=1


# zad1
# for i in l:
#     if i%2==0 and i>4:
#         for j in range(3,i,2):
#             if p[j]==0 and p[i-j]==0:
#                 print(j,i-j)
#                 break



#zad2
# print(g)
# for i in g:
#     dl=1
#     co=''
#     ile=1
#     jaki=i[0]
#     for j in range(len(i)-1):
#         if i[j]==i[j+1]:
#             co=co+i[j+1]
#             dl+=1
#         else:
#             if dl>ile:
#                 ile=dl
#                 jaki=co
#             co=i[j+1]
#             dl=1
#     print(jaki,ile)

#zad 3
#
# min=0
# for i in range(100):
#     liczba=l[i]
#     słowo=g[i]
#     if liczba==len(słowo):
#         p=(liczba,słowo)
#         if min==0 or p<min:
#             min=p
#
#
# print(min)
