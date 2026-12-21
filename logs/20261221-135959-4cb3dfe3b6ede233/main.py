a, b = map(int, input().split())
tong=0
for i in range(1,a):
    if a % i ==0:
       tong += i
    else:
      continue
tongb=0  
for i in range(1,b):
    if b % i == 0:
       tong += i
    else:
      Continue
if tong==b and tongb==a:
    print("true")
else:
    print("false")
  
    