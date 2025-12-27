n=int(input())
def a1_r(n):
    if n==1:
        return 3
    else:
        return 2*a1_r(n-1)+3

def a2_r(n):
    if n==1:
        return 3
    else:
        return n*a2_r(n-1)-1

def a3_r(n):
    if n==1 or n==2:
        return 1
    else:
        return a3_r(n-1)*a3_r(n-2)

print(a1_r(n))
print(a2_r(n))
print(a3_r(n))