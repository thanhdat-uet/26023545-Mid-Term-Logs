
m, n=map(int, input().split())
for i in range (min(m,n),0,-1):
    if m % i == 0 and n % i == 0 :
      print(i)
      break
     
      