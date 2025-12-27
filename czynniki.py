def czynniki_1(n):
    d=2
    while n>1:
        if n%d==0:
            print(d)
            n=n//d
        else:
            d+=1
    return n


def czynniki_2(n):
    d=2
    while n>1:
        while n%d==0:
            print(d)
            n=n//d
        d+=1
    return n

n=int(input(": "))
# print(czynniki_1(n))
print(czynniki_2(n))