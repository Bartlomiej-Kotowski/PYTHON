def szyfrowanie(s):
    w = ""
    i = 0
    while i < len(s):
        if i + 1 < len(s):
            w += s[i + 1] + s[i]
        else:
            w += s[i]
        i += 2
    return w


s=input("Napisz wyraz : ")
w=szyfrowanie(s)
print(w)