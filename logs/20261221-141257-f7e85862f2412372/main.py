n, k= map(int, input().split())
for i in range(1,1000):
    if 2 * x + k * i == n:
       print("Yes")
    else:
       print("No")