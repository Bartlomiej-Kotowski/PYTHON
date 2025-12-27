def pierwsza_optymalne(n):
    if n<2:
        return False
    d=2
    while d*d<=n:
        if n%d==0:
            return False
        d+=1
    return True


def pierwsza(n):
    if n<2:
        return False
    d=2
    while d<n:
        if n%d==0:
            return False
        d+=1
    return True


n=int(input(": "))
print(pierwsza_optymalne(n))
# print(pierwsza(n))