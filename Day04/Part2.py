grid = open("input2.txt").read().splitlines()
grid = [list(r) for r in grid]

def checkCell(row, col):
    global grid
    if row < 0 or row >= len(grid) or col < 0 or col >= len(grid[0]):
        return 0
    if grid[row][col] == '@':
        return 1
    return 0

def countNeighbours(row, col):
    global grid
    res = 0
    for i in range(row-1, row+2):
        for j in range(col-1, col+2):
            if (i != row or j != col):
                res += checkCell(i, j)
    return res
        
output = 0
isRemoving = True
while isRemoving:
    removedThisRound = 0
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] == '@' and countNeighbours(i, j) < 4:
                grid[i][j] = '.'
                removedThisRound += 1
    output += removedThisRound
    isRemoving = (removedThisRound > 0)

print(output)