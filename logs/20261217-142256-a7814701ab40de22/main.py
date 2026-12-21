def process_scores(data): 
    tong = 0
    for ten, diem in data :
        tong+=diem
    tb = tong / len(data) if data else 0.0
    ds = []
    for ten, diem in data:
        if diem >= tb:
            ds.append(ten)
    ds.sort()
    return (round(tb, 2), ds)