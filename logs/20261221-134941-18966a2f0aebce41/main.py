x, y=map(int, input().split())
r=int(input())
a, b = map(int, input().split())
if a * a + b * b < r * r :
   print("A(x, y) nam tren duong tron")
else:
   print( "A(x, y) nam ngoai duong tron")