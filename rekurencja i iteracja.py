n=int(input())

def a1_i(n):
    while n!=1:
        return 2*a1_i(n-1)+3
    else:
        return 3

def a2_i(n):
    while n!=1:
        return n * a2_i(n - 1) - 1
    else:
        return 3


def a3_i(n):
    while n!=1 and n!=2:
        return a3_i(n-1)*a3_i(n-2)
    else:
        return 1

print(a3_i(n))