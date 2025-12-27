f=open("bledne.txt").read()
l=f.split("\n")


k=[]
def podziel(a):
    a=str(a)
    g=a.split(" ")
    d=[]
    for i in g:
        i=int(i)
        d.append(i)
    return d
for i in l:
    k.append(podziel(i))


# zad 1
# ile=0
# max=0
# for i in k:
#     if len(i)>=5:
#         if sum(i)==(int(i[0])+int(i[-1]))/2*len(i):
#             ile+=1
#             if int(i[1])-int(i[0])>max:
#                 max=i[1]-i[0]
# print(max,ile)

def czy_szescian(n):
 i=-1000
 while i<=1000:
  if i*i*i==n:return True
  i+=1
 return False
#
# zad 2
# max=0
# for j in k:
#     for i in j:
#         if czy_szescian(i)==True:
#             if max<i:
#                 max=i
#     if max!=0:
#         print(j,max)
#         max=0

def znajdz_blad(C):
    R = []
        R.append(C[i] - C[i-1])
    N = max(set(R), key=R.count)
    for i in range(1, len(C)):
        if C[i] - C[i-1] != N:
            if i+1 < len(C) and C[i+1] - C[i] == N:
                return C[i]
            else:
                return C[i-1]
    return None

for i in k:
    print(znajdz_blad(i))