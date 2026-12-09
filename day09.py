import numpy as np
from collections import defaultdict
data = open('data09.txt')


def print_board(board):
    for y in range(1, board.shape[0]-1):
        s = ""
        for x in range(1, board.shape[1]-1):
            s += board[y,x]
        print(s)

def print_cost(board):
    costs = {"|": 2, "-":3, "F":5, "7":7, "L":11, "J":13}
    cost = 0
    for y in range(1, board.shape[0]-1):
        s = ""
        for x in range(1, board.shape[1]-1):
            key = board[y,x]
            if key in costs.keys():
                cost += costs[key] * (1+(y-1)+((x-1)*1000))
    print(cost)

arr = []
for line in data:
    line = line.strip()
    if arr == []:
        arr.append(list((len(line)+2)*"#"))
    line = "#" + line + "#"
    arr.append(list(line))
arr.append(list((len(line))*"#"))
arr = np.array(arr)


candidates = defaultdict(lambda: set(["7","F","J","L","|", "-"]))
changing = True
while changing:
    changing = False
    for y in range(1, arr.shape[0]-1):
        for x in range(1, arr.shape[1]-1):
            if arr[y,x] != ".":
                continue

            if arr[y,x-1] in ["|", "7", "J", "#"] or candidates[(y,x-1)].issubset(set(["|", "7", "J"])):
                candidates[(y,x)].remove("J") if "J" in candidates[(y,x)] else 1
                candidates[(y,x)].remove("7") if "7" in candidates[(y,x)] else 1
                candidates[(y,x)].remove("-") if "-" in candidates[(y,x)] else 1
            if arr[y,x+1] in ["|", "L", "F", "#"] or candidates[(y,x+1)].issubset(set(["|", "L", "F"])):
                candidates[(y,x)].remove("F") if "F" in candidates[(y,x)] else 1
                candidates[(y,x)].remove("L") if "L" in candidates[(y,x)] else 1
                candidates[(y,x)].remove("-") if "-" in candidates[(y,x)] else 1
            if arr[y-1,x] in ["-", "L", "J", "#"] or candidates[(y-1,x)].issubset(set(["-", "L", "J"])):
                candidates[(y,x)].remove("J") if "J" in candidates[(y,x)] else 1
                candidates[(y,x)].remove("L") if "L" in candidates[(y,x)] else 1
                candidates[(y,x)].remove("|") if "|" in candidates[(y,x)] else 1
            if arr[y+1,x] in ["-", "F", "7", "#"] or candidates[(y+1,x)].issubset(set(["-", "F", "7"])):
                candidates[(y,x)].remove("7") if "7" in candidates[(y,x)] else 1
                candidates[(y,x)].remove("F") if "F" in candidates[(y,x)] else 1
                candidates[(y,x)].remove("|") if "|" in candidates[(y,x)] else 1

            if len(candidates[(y,x)]) == 0:
                raise AssertionError
            if len(candidates[(y,x)]) == 1:
                arr[y,x] = list(candidates[(y,x)])[0]
                changing = True
                continue

            if arr[y-1,x] == "-" and arr[y+1,x] == "-":
                arr[y,x] = "-"
                changing = True
                continue
            if arr[y, x-1] == "|" and arr[y, x+1] == "|":
                arr[y,x] = "|"
                changing = True
                continue

            for cand in candidates[(y,x)]:
                if cand=="-":
                    if arr[y,x-1] in ["F","L","-"] and arr[y,x+1] in ["7","J","-"]:
                        arr[y,x] = "-"
                        changing = True
                        continue
                if cand=="|":
                    if arr[y-1,x] in ["F","7","|"] and arr[y+1,x] in ["L","J","|"]:
                        arr[y,x] = "|"
                        changing = True
                        continue
                if cand=="F":
                    if arr[y,x+1] in ["J","7","-"] and arr[y+1,x] in ["L","J","|"]:
                        arr[y,x] = "F"
                        changing = True
                        continue
                if cand=="7":
                    if arr[y,x-1] in ["F","L","-"] and arr[y+1,x] in ["L","J","|"]:
                        arr[y,x] = "7"
                        changing = True
                        continue
                if cand=="J":
                    if arr[y,x-1] in ["F","L","-"] and arr[y-1,x] in ["F","7","|"]:
                        arr[y,x] = "J"
                        changing = True
                        continue
                if cand=="L":
                    if arr[y,x+1] in ["7","J","-"] and arr[y-1,x] in ["F","7","|"]:
                        arr[y,x] = "L"
                        changing = True
                        continue
print_cost(arr)

