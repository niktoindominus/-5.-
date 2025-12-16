slovos = ["America", "Apple", "Day", "Internet"]
slovos_sort = []
slovos_sort.append(slovos[0])
n = 0
for i in slovos:
    if len(i) > n:
        slovos_sort.append(i)
    else:
        slovos_sort.insert(0, i)
    n = len(i)
        
print(slovos_sort)