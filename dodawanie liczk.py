a=input()
b=input()
p=int(input())
if len(a)<len(b):
    a='0'*(len(b)-len(a))+a
    # while len(a)<len(b):
    #     a='0'+a
else:
    b='0'*(len(a)-len(b))+b
w=""
prz=0
for i in range(len(a)-1,-1,-1):
    if 65<=ord(a[i]) and ord(b[i])<65:
        d = ord(a[i])-55 + int(b[i]) + prz
    elif 65>ord(a[i]) and ord(b[i])>=65:
        d = ord(b[i]) - 55 + int(a[i]) + prz
    elif 65<=ord(a[i]) and ord(b[i])>=65:
        d = ord(a[i])-55 + ord(b[i])-55 + prz
    else:
        d=int(a[i])+int(b[i])+prz
    if d%p>=10:
        w=chr(d%p+55)+w
    else:
        w=str(d%p)+w
    prz=d//p
if prz>0:
    if prz>=10:
        chr(prz + 55) + w
    else:
        w = str(prz) + w
print(w)
