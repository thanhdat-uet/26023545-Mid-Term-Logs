cafe_khong_duong=list(map(int, input().split()))
tra_sua=list(map(int, input().split()))
giao=[]
for x in cafe_khong_duong:
    if (x in tra_sua) and (x not in giao):
       giao.append(x)
print(giao)      