def czy_anagram(a,b):
    d=0
    c=0
    for i in range(25):
        for j in a:
            if j==chr(65+i):
                d+=1
        for j in b:
            if j==chr(65+1):
                c+=1
        if d==c:
            d=0
            c=0
        else:
            return False
    return True