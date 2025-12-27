def czynniki(n):
    d=2
    while n>1:
        while n%d==0:
            print(d)
            n=n//d
        d+=1
    return n

n=int(input(": "))
print(czynniki(n))