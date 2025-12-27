a = float(input())
b = int(a)
if a > 0:
   if a - b > 0:
       x = float(a)
       p = 2
       def zamiana(x, p):
           w = ""
           while x > 0:
               if x % p < 10:
                   w = str(x % p) + w
               x //= p
           return w
       def d(x, p):
           c = int(x)
           w = zamiana(c, p) + ","
           rz = x - c
           ile = 0
           while rz > 0 and ile < 4:
               rz = rz * p
               if int(rz) < 10:
                   w += chr(int(rz) + 48)
               rz = rz - int(rz)
               ile += 1
           return w
       g = d(x, p)
       print("0" + str(g), "U1")
       print("0" + str(g), "U2")
   else:
       a = int(a)
       w = ""
       while a > 0:
           if a % 2 < 10:
               w = str(a % 2) + w
           a = a // 2
       print("0" + str(w), "U1")
       print("0" + str(w), "U2")
else:
   if (-a) - (-b) > 0:
       x = float(-a)
       p = 2
       def zamiana(x, p):
           w = ""
           while x > 0:
               if x % p < 10:
                   w = str(x % p) + w
               x //= p
           return w
       def dor(x, p):
           c = int(x)
           w = zamiana(c, p) + ","
           rz = x - c
           ile = 0
           while rz > 0 and ile < 4:
               rz = rz * p
               if int(rz) < 10:
                   w += chr(int(rz) + 48)
               rz = rz - int(rz)
               ile += 1
           return w
       g = dor(x, p)
       d=""
       for i in str(g):
           if i=="0":
               d=d+"1"
           elif i=="1":
               d=d+"0"
           else:
               d=d+i
       print("1" + d, "U1")
       for i in range(len(g)):
           if g[-(i+1)]=="1":
               h=d[:-(i+1)]
               e=g[-(i+1):]
               break
       print("1"+h+e, "U2")
   else:
       d=""
       a = int(a)
       a=a*-1
       w = ""
       while a > 0:
           if a % 2 < 10:
               w = str(a % 2) + w
           a = a // 2
       for i in str(w):
           if i=="0":
               d=d+"1"
           elif i=="1":
               d=d+"0"
           else:
               d=d+i
       print("1" + d, "U1")
       for i in range(len(w)):
           if w[-(i+1)]=="1":
               h=d[:-(i+1)]
               e=w[-(i+1):]
               break
       print("1"+h+e, "U2")