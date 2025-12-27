f=open("hasla.txt").read()
l=f.split("\n")

def sum(i):
    for j in range(len(i) - 1):
        if ord(i[j]) + ord(i[j+1]) == 220:
            return True
    return False
for i in l:
    if sum(i)==True:
        print(i)
    else:
        continue

