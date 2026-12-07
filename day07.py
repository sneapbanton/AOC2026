from collections import defaultdict
import numpy as np
data = open('data07.txt')

coords = defaultdict(lambda:None)
unused = [] 
for line in data:
    if "\n" in line:
        line = line.strip()
    if "is at" in line:
        key, coord = line.split(" is at ")
        x, y = coord.split(",")
        coords[key] = (int(x), int(y))
    elif "from" in line:
        target, rest = line.split(" is ")
        d, src = rest.split(" from ")
        dx, dy = d.split(",")
        unused.append((src, target, int(dx), int(dy)))
    elif "between" in line:
        target, rest = line.split(" is between ")
        src1,src2 = rest.split(" and ")
        unused.append((src1,src2,target))
    else:
        print("Unknown", line)

while (coords["SHOVEL"] == None):
    new_unused = []
    for i in range(len(unused)):
        instr: tuple = unused[i]
        src, *_ = instr

        if len(instr) == 3:
            src1, src2, target = instr
            if coords[src1] and coords[src2]:
                x = int(np.mean([coords[src1][0],coords[src2][0]]))
                y = int(np.mean([coords[src1][1],coords[src2][1]]))
                coords[target] = (x,y)
            else:
                new_unused.append(instr)
        elif len(instr) == 4:
            src, target, dx, dy = instr
            if coords[src]:
                x = coords[src][0]+dx
                y = coords[src][1]+dy
                coords[target] = (x,y)
            else:
                new_unused.append(instr)
        else:
            print("unknown", instr)
    unused = new_unused

print(coords["SHOVEL"])


# Part 2


from collections import defaultdict
import numpy as np
data = open('data07.txt')

coords = defaultdict(lambda:None)
unused = [] 
for line in data:
    if "\n" in line:
        line = line.strip()
    if "is at" in line:
        key, coord = line.split(" is at ")
        x, y = coord.split(",")
        coords[key] = (int(x), int(y))
    elif "from" in line:
        target, rest = line.split(" is ")
        d, src = rest.split(" from ")
        dx, dy = d.split(",")
        unused.append((src, target, int(dx), int(dy)))
    elif "between" in line:
        target, rest = line.split(" is between ")
        src1,src2 = rest.split(" and ")
        unused.append((src1,src2,target))
    else:
        print("Unknown", line)

print(coords["FJP"])
print(coords["FVGCD"])
print(coords["HNGJJ"])
print(coords["SFR"])
print(coords["Q"])

while (coords["X"] == None):
    new_unused = []
    for i in range(len(unused)):
        instr: tuple = unused[i]
        src, *_ = instr

        if len(instr) == 3:
            src1, src2, target = instr
            if coords[src1] and coords[src2]:
                x = int(np.mean([coords[src1][0],coords[src2][0]]))
                y = int(np.mean([coords[src1][1],coords[src2][1]]))
                coords[target] = (x,y)
            else:
                new_unused.append(instr)
        elif len(instr) == 4:
            src, target, dx, dy = instr
            if coords[src]:
                x = coords[src][0]+dx
                y = coords[src][1]+dy
                coords[target] = (x,y)
            else:
                new_unused.append(instr)
        else:
            print("unknown", instr)
    unused = new_unused

print(coords["X"])
    