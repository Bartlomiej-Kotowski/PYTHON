f = open("ciagi.txt").read()
l = f.split("\n")
# print(l)

lista = []
for j in l:
    def horner(j):
        h = 0
        for i in j:
            if ord(i) < 65:
                h = h * 2 + int(i)
        return h
    lista.append(horner(j))
print(lista)

def pierwsza(n):
    if n < 2:
        return False
    d=2
    while d*d<=n:
        if n % d == 0:
            return False
        d+=1
    return True

ile=0
for i in lista:
    a=2
    b=int(i)//a
    while a<int(i)//2:
        if a*b==int(i):
            if pierwsza(a)==True and pierwsza(b)==True:
                ile=ile+1
                continue
            else:
                b=b-1
                if b<=0:
                    a=a+1
                    b=int(i)//a
                    if a<int(i)//2:
                        break
        else:
            continue
print(ile)























# def
#     if i==4 or i<=6:
#         if i%2==0:
#             False
#         else:
#            if i%3==0:
#                False
#            else:
#                if i%5==0:
#                     False
#                else:
#                    True
