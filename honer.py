def horner(x,p):
    h=0
    for i in x:
        if ord(i)<65: #cyfra
            # h=h*p+int(i)
            h=h*p+ord(i)-48
            print(h)
        else:
            h=h*p+ord(i)-55
            print(h)
    return h
x=input()
p=int(input())
print(horner(x,p))


