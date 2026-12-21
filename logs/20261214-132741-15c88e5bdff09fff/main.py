d = list(input().split())
k = int(input())
ketqua={}
for i in range(1,len(d),2):
  if int(d[i])>k:
    ketqua[d[i-1]] = int(d[i])
print(ketqua)      