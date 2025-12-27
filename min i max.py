# nieoptymalnie
def minimax(t):
    min=t[0]
    max=t[0]
    for i in range(1,len(t)):
        if min>t[i]:
            min=t[i]
        if max<t[i]:
            max=t[i]
    return min,max
t=[42,53,23,81,3,33,54,29,66]
print(minimax(t))


#optymalnie
def minimax_o(t):
    min=1000000000000000000000
    max=0
    if len(t)%2==0:
        for i in range(len(t)//2):
            h=t[2*i]
            c=t[(2*i)+1]
            if h>c:
                if min>c:
                    min=c
            else:
                if min>h:
                    min=h
            if h < c:
                if max < c:
                    max = c
            else:
                if max < h:
                    max = h
    else:
        for i in range(len(t)//2):
            h=t[2*i]
            c=t[(2*i)+1]
            if h > c:
                if min > c:
                    min = c
            else:
                if min > h:
                    min = h
            if h < c:
                if max<c:
                    max=c
            else:
                if max<h:
                    max=h
        if min>t[-1]:
            min=t[-1]
        if max<t[-1]:
            max=t[-1]
    return min,max
print(minimax_o(t))





