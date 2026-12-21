a, b=map(int, input().split())
tong = 0
if a > b:
   continue
else:   
    for n in range(a,b+1):
        if n < 2:
           Continue
        i = 2

        while i * i <= n:
              if n % i == 0:
                 break
                 i += 1
        else:
            tong += n
print(tong)      