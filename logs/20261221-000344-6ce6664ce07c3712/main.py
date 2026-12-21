n=int(input())
n= abs(n)
if n == 0:
  sokitu=1
else:
  sokitu=0
  while n > 0:
    sokitu+=1
    n = n // 10
print(sokitu)    