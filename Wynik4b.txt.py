f=open("hasla.txt").read()
l=f.split("\n")

for i in l:
    z=i
    k=i[::-1]
    if z==k:
        print(i)
    else:
        continue