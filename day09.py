import numpy as np
data = open('data09.txt')


def print_board(board):
    for y in range(board.shape[0]):
        s = ""
        for x in range(board.shape[1]):
            s += board[y,x]
        print(s)

arr = []
for line in data:
    line = line.strip()
    arr.append(list(line))

arr = np.array(arr)
print_board(arr)
print()

if arr[0,0] == "." and arr[1,0] in [".","|", "L", "J"] and arr[0,1] in [".", "-", "7", "F"]:
    arr[0,0] = "F"
if arr[0,arr.shape[1]-1] == "." and arr[0,arr.shape[1]-2] in [".","-", "F", "L"] and arr[1,arr.shape[1]-1] in [".", "|", "L", "J"]:
    arr[0,arr.shape[1]-1] = "7"
if arr[arr.shape[0]-1,0] == "." and arr[arr.shape[1]-2,0] in [".","|", "F", "7"] and arr[arr.shape[1]-1,1] in [".", "-", "7", "J"]:
    arr[arr.shape[1]-1,0] = "L"
if arr[arr.shape[0]-1,arr.shape[1]-1] == "." and arr[arr.shape[0]-1,arr.shape[1]-2] in [".","-", "F", "L"] and arr[arr.shape[0]-2,arr.shape[1]-1] in [".", "|", "7", "F"]:
    arr[arr.shape[0]-1,arr.shape[1]-1] = "J"
changing = True
while changing:
    changing = False
    for y in range(arr.shape[1]):
        for x in range(arr.shape[0]):
            if arr[y,x] != ".":
                continue
            candidates = set(["F", "7", "J", "L", "|", "-"])
            if x-1 >= 0:
                if arr[y,x-1] not in [".", "F", "L", "-"]:
                    [candidates.remove(x) for x in ["7", "J", "-"] if x in candidates]
            if x+1 < arr.shape[1]:
                if arr[y,x+1] not in [".", "J", "7", "-"]:
                    [candidates.remove(x) for x in ["F", "L", "-"] if x in candidates]
            if y-1 >= 0:
                if arr[y-1,x] not in [".", "F", "7", "|"]:
                    [candidates.remove(x) for x in ["J", "L", "|"] if x in candidates]
            if y+1 < arr.shape[0]:
                if arr[y+1,x] not in [".", "J", "L", "|"]:
                    [candidates.remove(x) for x in ["F", "7", "|"] if x in candidates]
            
            if len(candidates) == 1:
                arr[y,x] = list(candidates)[0]
                changing = True
                continue

            if x > 0 and x < arr.shape[1]-1:
                if arr[y, x-1] in ["F", "L", "-"] and arr[y,x+1] in ["7", "J", "-"]:
                    arr[y,x] = "-"
                    changing = True
                    continue
            if y > 0 and y < arr.shape[0]-1:
                if arr[y-1, x] in ["7", "F", "|"] and arr[y+1,x] in ["J", "L", "|"]:
                    arr[y,x] = "|"
                    changing = True
                    continue

            if x > 0 and y > 0:
                if arr[y, x-1] in ["F", "L", "-"] and arr[y-1,x] in ["7", "F", "|"]:
                    arr[y,x] = "J"
                    changing = True
                    continue
            if x > 0 and y < arr.shape[0]-1:
                if arr[y, x-1] in ["F", "L", "-"] and arr[y+1,x] in ["J", "L", "|"]:
                    arr[y,x] = "7"
                    changing = True
                    continue
            if x < arr.shape[1]-1 and y > 0:
                if arr[y, x+1] in ["J", "7", "-"] and arr[y-1,x] in ["7", "F", "|"]:
                    arr[y,x] = "L"
                    changing = True
                    continue
            if x < arr.shape[1]-1 and y < arr.shape[0]-1:
                if arr[y, x+1] in ["J", "7", "-"] and arr[y+1,x] in ["J", "L", "|"]:
                    arr[y,x] = "F"
                    changing = True
                    continue

            if x > 0 and y > 0 and y < arr.shape[0]-1:
                if arr[y, x-1] in ["F", "L", "-"] and arr[y-1,x] not in ["7", "F", "|"] and arr[y+1, x]==".":
                    arr[y,x] = "7"
                    changing = True
                    continue
            if x > 0 and y > 0 and y < arr.shape[0]-1:
                if arr[y, x-1] in ["F", "L", "-"] and arr[y+1,x] not in ["J", "L", "|"] and arr[y-1, x]==".":
                    arr[y,x] = "J"
                    changing = True
                    continue
            if x > 0 and x < arr.shape[1]-1 and y > 0:
                if arr[y, x+1] not in ["J", "7", "-"] and arr[y-1,x] in ["7", "F", "|"] and arr[y,x-1]==".":
                    arr[y,x] = "J"
                    changing = True
                    continue
            if x > 0 and x < arr.shape[1]-1 and y < arr.shape[0]-1:
                if arr[y, x+1] not in ["J", "7", "-"] and arr[y+1,x] in ["J", "L", "|"] and arr[y,x-1]==".":
                    arr[y,x] = "7"
                    changing = True
                    continue
                
            if x > 0 and y > 0 and y < arr.shape[0]-1:
                if arr[y, x-1] in ["F", "L", "-"] and arr[y-1,x] not in ["7", "F", "|"] and arr[y+1, x]==".":
                    arr[y,x] = "7"
                    changing = True
                    continue
            if x > 0 and y > 0 and y < arr.shape[0]-1:
                if arr[y, x-1] in ["F", "L", "-"] and arr[y+1,x] not in ["J", "L", "|"] and arr[y-1, x]==".":
                    arr[y,x] = "J"
                    changing = True
                    continue
            if x > 0 and x < arr.shape[1]-1 and y > 0:
                if arr[y, x+1] not in ["J", "7", "-"] and arr[y-1,x] in ["7", "F", "|"] and arr[y,x-1]==".":
                    arr[y,x] = "J"
                    changing = True
                    continue
            if x > 0 and x < arr.shape[1]-1 and y < arr.shape[0]-1:
                if arr[y, x+1] not in ["J", "7", "-"] and arr[y+1,x] in ["J", "L", "|"] and arr[y,x-1]==".":
                    arr[y,x] = "7"
                    changing = True
                    continue
            


            


            

print_board(arr)