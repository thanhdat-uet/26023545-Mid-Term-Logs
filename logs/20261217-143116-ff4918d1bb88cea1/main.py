def process_scores(data): 
    if len(data) == 0:
      return (0.0, [])
    tong = 0
    for ten, diem in data :
        tong= tong + diem
    tb = tong / len(data)
    ds = []
    for ten, diem in data :
        if diem >= tb:
           ds.append(ten)
     ds.sort()
     return (round(tb, 2), ds)
data = eval(input())
kq = str(f process_scores(data))
print(kq.replace('',:''))