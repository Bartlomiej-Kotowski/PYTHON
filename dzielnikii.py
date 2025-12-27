f=open("liczby.txt").read()
l=f.split("\n")

#zad dz1
# ile=0
# a=None
# b=None
# for i in l:
#     i=int(i)
#     if i<1000:
#         if ile==0:
#             a=int(i)
#             ile+=1
#         else:
#             ile+=1
#             b=a
#             a=int(i)
# print(a,b,ile)
#zad 2
# def dzielniki_optymalne(n):
#     d=1
#     ile=0
#     while d*d<n:
#         if n%d==0:
#             ile+=2
#         d+=1
#     if d*d==n:
#         ile+=1
#     return ile
# d=[]
# ile=0
# for i in l:
#     i=int(i)
#     if dzielniki_optymalne(i)==18:
#         d.append(i)
#         ile+=1
# d.sort()
# print(ile,d)
#zad 3
def pierwsza_optymalne(n):
    if n<2:
        return False
    d=2
    while d*d<=n:
        if n%d==0:
            return False
        d+=1
    return True
max=0
for i in l:
    if pierwsza_optymalne(int(i))==True and int(i)>max:
        max=int(i)
print(max)