def dzielniki_optymalne(n):
    d=1
    while d*d<n:
        if n%d==0:
            print(d,n//d)
        d+=1
    if d*d==n:
        print(d)
    return n

def dzielniki(n):
    d=1
    while d<n:
        if n%d==0:
            print(d,n//d)
        d+=1
    return n

def zlicz_dziel(n):
    ile=0
    for i in range(1,n+1):
        if n%i==0:
            ile+=1
    return ile

def zlicz_dziel_op(n):
    ile=0
    d=1
    while d*d<n:
        if n%d==0:
            ile+=2
        d+=1
    if d*d==n:
        ile+=1
    return ile


n=int(input(": "))
# print(dzielniki(n))
# print(dzielniki_optymalne(n))
print(zlicz_dziel(n))
# print(zlicz_dziel_op(n))