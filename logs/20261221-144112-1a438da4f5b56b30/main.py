x, y=map(float, input().split())
r=float(input())
a, b = map(float, input().split())
if a * a + b * b < r * r - x*x + y*y:
   print("A(" + f"{a:.2f}, "f"{b:.2f}" + ")"   " nam tren duong tron")
else:
   print("A(" + f"{a:.2f}, " f"{b:.2f}" + ")"   " nam ngoai duong tron")