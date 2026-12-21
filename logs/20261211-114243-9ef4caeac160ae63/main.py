thanhdat= list(input().split())
d={}
for s in thanhdat:
    d[s] = d.get(s,0) + 1
print(d)  
  
