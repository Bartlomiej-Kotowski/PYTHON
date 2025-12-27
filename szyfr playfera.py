#szyfrowanie
wyraz=input()
if len(wyraz)%2!=0:
    wyraz=wyraz+"X"
z=[]
a=65
for j in range(5):
    n=[]
    for j in range(5):
        l=[chr(a)]
        n.append(l)
        if a==73:
            a+=2
        else:
            a+=1
    z.append(n)
for i in z:
    print(i)
tekst=0
ww=""
for i in range(len(wyraz)//2):
    w=wyraz[tekst:tekst+2]
    x=0
    y=0
    x0=0
    y0=0
    x1=0
    y1=0
    for i in z:
        x=0
        y=y+1
        for k in i:
            if w[0]==k[0]:
                x0=x
                y0=y-1
            elif w[1]==k[0]:
                x1=x
                y1=y-1
            x=x+1
    # print(w, x0, y0, x1, y1)
    tekst=tekst+2
    if y0==y1:
        x0=x0+1
        x1=x1+1
        if x0>5:
            x0=x0-5
        if x1>5:
            x1=x1-5
    elif x0==x1:
        y0=y0+1
        y1=y1+1
        if y0>5:
            y0=y0-5
        if y1>5:
            y1=y1-5
    else:
        x0,x1=x1,x0
    # print(x0, y0, x1, y1)
    alfa0=z[y0]
    alfa00=alfa0[x0]
    alfa1=z[y1]
    alfa11=alfa1[x1]
    l0=alfa00[0]
    l1=alfa11[0]
    ww=ww+l0+l1
print(ww)
#odszyfrowywanie
aa=ww

z=[]
a=65
for j in range(5):
    n=[]
    for j in range(5):
        l=[chr(a)]
        n.append(l)
        if a==73:
            a+=2
        else:
            a+=1
    z.append(n)
for i in z:
    print(i)
bb=0
ww=""
for ii in range(len(aa)//2):
    w=aa[bb:bb+2]
    x=0
    y=0
    x0=0
    y0=0
    x1=0
    y1=0
    for i in z:
        x=0
        y=y+1
        for k in i:
            x=x+1
            if w[0]==k[0]:
                x0=x
                y0=y
            elif w[1]==k[0]:
                x1=x
                y1=y

    bb=bb+2
    if y0 == y1:
        x0 = x0 - 1
        x1 = x1 - 1
        if x0 <0:
            x0 = x0 + 5
        if x1 < 0:
            x1 = x1 + 5
    elif x0 == x1:
        y0 = y0 - 1
        y1 = y1 - 1
        if y0 < 0:
            y0 = y0 + 5
        if y1 < 0:
            y1 = y1 + 5
    else:
        x0, x1 = x1, x0

    tym0 = z[y0 - 1]
    tym00 = tym0[x0 - 1]
    tym1 = z[y1 - 1]
    tym11 = tym1[x1 - 1]
    l0 = tym00[0]
    l1 = tym11[0]
    ww = ww + l0 + l1
    if ww[-1]=='X':
        ww=ww[0:-1:]
print(ww)
