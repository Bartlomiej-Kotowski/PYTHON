f=open("sygnaly.txt").read()
l=f.split("\n")

def zad3(j):
    for i in j:
        for d in j:
            ile=0
            if ord(i)>=ord(d):
                if ord(i)-ord(d)<=10:
                    ile+=0
                else:
                    return False
            else:
                if ord(d)-ord(i)<=10:
                    ile+=0
                else:
                    return False
    return True

for i in l:
    if zad3(i)==True:
        print(i)






