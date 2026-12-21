a, b, c=map(int, input().split())
if a + b <= c and b + c <= a and c + a <= b :
   print( "Khong phai tam giac")
elif a==b==c:
   print("Tam giac deu")
elif a==b or b==c:
   print( "Tam giac can")
else:
   print("Tam giac thuong")