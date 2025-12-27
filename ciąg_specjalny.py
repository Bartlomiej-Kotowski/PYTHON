def ciag_specjalny(k):
    if k<=0:
        return "k musi być liczbą większą od zera."
    if k==1 or k==2:
        return 1

    g=[0]*(k+1)
    g[1]=1
    g[2]=1
    for i in range(3,k+1):
        if i%2==0:
            g[i]=g[i-1]+g[i-2]+g[i-3]
        else:
            g[i]=g[i-1]
    return g[k]


int(input(" "))
print(ciag_specjalny(1))
