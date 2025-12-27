def iloczyn(x,y):
    ile=0
    if y==1:
        return x
    else:
        k=y//2
        z=iloczyn(x,k)
        if y%2==0:
            print(1,"bbbbbbbbbb")
            return z+z
        else:
            print(2,"aaaaaaaaaaaaaa")
            return x+z+z
print(iloczyn(112,112))
