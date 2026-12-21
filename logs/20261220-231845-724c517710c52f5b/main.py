n=int(input())
while n <= 0 :
  n = int(input())
if n < 2:
  print(False)
else:
  songuyento=True
  for i in range (2,n):
      if n % i == 0:
        songuyento=False
        break
  print(songuyento)  