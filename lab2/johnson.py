def johnson(processing_times):
    n = len(processing_times)
    m = len(processing_times[0])
    
    virtual_times = []
    for j in range(n):
        if m == 2:
            v1 = processing_times[j][0]
            v2 = processing_times[j][1]
        elif m == 3:
            v1 = processing_times[j][0] + processing_times[j][1]
            v2 = processing_times[j][1] + processing_times[j][2]
        else:
            # Dla m > 3: pierwsza maszyna = suma do m-1, ostatnia = suma od 1
            v1 = sum(processing_times[j][:m-1])
            v2 = sum(processing_times[j][1:])
        virtual_times.append((j, v1, v2))
    
    L, G = [], []
    for job in virtual_times:
        if job[1] <= job[2]:
            L.append(job)
        else:
            G.append(job)
    
    L.sort(key=lambda x: x[1])
    G.sort(key=lambda x: x[2], reverse=True)
    
    ordered = L + G
    return [job[0] for job in ordered]
