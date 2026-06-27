def getNumMovable(grid):
    zeroes = [[0 for i in range(len(grid[0]) + 2)] for j in range(len(grid)+2)]
    
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if (grid[i][j] == "@"):
                for burni in range(3):
                    for burnj in range(3):
                        if (burnj == 1 and burni == 1):
                            continue
                        zeroes[i + burni][j + burnj] += 1
    
    counter = 0
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if (grid[i][j] == "@" and zeroes[i+1][j+1] < 4):
                counter += 1
                grid[i][j] = "x"
    print(grid)
    
    if (counter == 0):
        return 0
    else: 
        return counter + getNumMovable(grid)



with open("input.txt", "r") as file:
    lines = [[char for char in line.strip()] for line in file]
    print(getNumMovable(lines))

