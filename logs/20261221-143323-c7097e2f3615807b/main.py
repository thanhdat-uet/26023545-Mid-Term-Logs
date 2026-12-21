x, y=map(int, input().split())
r=int(input())
a, b = map(int, input().split())
if a * a + b * b < r * r :
   print("A(" + f"{a:.2f}" + ", " f"{b:.2f}" + ")"   " nam ngoai duong tron")
else:
   print( "A(" + f"{a:.2f}" + f"{b:.2f}" + ")"   "nam ngoai duong tron")