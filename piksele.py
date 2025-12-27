f=open("dane.txt").read()
x=f.split(" ")
d=f.split('\n')
print(d)
# print(x)


l=[]#zad 1
for i in x:
    if "\n" not in i:
        i=int(i)
        l.append(i)
print(max(l))
print(min(l))

def czy_palindrom(a):#zad 2
    w=a[::-1]
    if a==w:
        return True
    else:
        return False
ile=0
for i in d:

    if czy_palindrom(i)==False:
        ile+=1
print(ile)