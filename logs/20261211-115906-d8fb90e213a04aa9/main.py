d = eval(input())
k = int(input())
ketqua={}
for key in d:
    if d[key] > k:
       ketqua[key] = d[key]
print(ketqua)      