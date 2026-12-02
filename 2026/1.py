h = {}

with open("inp.txt") as f:
    for line in f.readlines():
        line = line.replace("\n", "")
        if line in h:
            h[line] += 1
        else:
            h[line] = 1

mc = list(h.values())
mc.sort()

mc = mc[:3] # pt2
#mc = mc[-3:] # pt1
mul = 1
for k,v in h.items():
    if v in mc:
        print(v, k)
        mul *= int(k)

print(mul)

#roygbv