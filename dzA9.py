slovos = ["Ameba", "Chto-to", "Chicken"]
maximum = ""

for i in slovos:
    if len(i) > len(maximum):
        maximum = i
        
print(maximum)