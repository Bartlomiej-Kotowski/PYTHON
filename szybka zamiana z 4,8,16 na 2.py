a=input()
s=int(input("podaj system w którym jest liczba "))
p=2
h = 0
w = ""
if s==4 or s==8 or s==16:
    for i in a:
        if ord(i)<65:
            h=h*s+int(i)
        else:
            h=h*p+ord(i)-55
if s==4 or s==8 or s==16:
    while h > 0:
        if h % 2 < 10:
            w = str(h % 2) + w
        h=h//2
    print(w)