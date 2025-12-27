a=int(input("Podaj liczbę: "))
b=2
while a>1:
  if a%b==0:
    a=a//b
    print(b)
    b=2
  else:
    b+=1