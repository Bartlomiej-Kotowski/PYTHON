f=open("hasla.txt").read()
l=f.split("\n")
p=0
np=0

for i in l:
    if len(i)%2==1:
        np=np+1
    else:
        p=p+1

print("Parzystych jest:",p)
print("Nieparzystych jest:",np)

