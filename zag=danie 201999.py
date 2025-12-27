li=int(input())
def suma(li):
    for a in range(1,li):
        for b in range(1,li):
            if (a*a)+(b*b)==li:
                return a,b

print(suma(li))

