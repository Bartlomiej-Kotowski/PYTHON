# x=int(input())
# p=int(input())
# w=""
# def z10_dowolny_r(x,p,w):
#     if x==0:
#         print(w)
#     else:
#         if x%p<10:
#             w=str(x%p)+w
#             z10_dowolny_r(x//p,p,w)
#         else:
#             w=chr(x%p+55)+w
#             z10_dowolny_r(x//p,p,w)
# print(z10_dowolny_r(x,p,w))

def z10_dowolny(x,p):
    w=""
    while x>0:
        if x%p<10:
            # w=str(x%p)+w
            w=chr(x%p+48)+W
        else:
            w=chr(x%p+55)+w
        x=x//p
    return w
x=int(input())
p=int(input())
print(z10_dowolny(x,p))
