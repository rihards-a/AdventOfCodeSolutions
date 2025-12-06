def count_remove(data):
    new_grid = data
    result = 0
    # first row ------------------------------
    # first column
    if data[0][0]: 
        new_grid[0][0] = 0
        result += 1
    # middle columns
    for i in range(1, len(data[0])-1):
        if data[0][i]:
            count = -1 # self doesn't count
            for j in range(3):
                if data[1][i-1+j]: count += 1
                if data[0][i-1+j]: count += 1
            if count < 4: 
                new_grid[0][i] = 0
                result += 1
    # last column
    if data[0][-1]: 
        new_grid[0][-1] = 0
        result += 1
    # first row ------------------------------

    # middle rows ------------------------------
    for n in range(1, len(data)-1):
        # first column
        if data[n][0]: 
            count = -1 # self doesn't count
            for j in range(2):
                if data[n-1][0+j]: count += 1
                if data[n][0+j]: count += 1
                if data[n+1][0+j]: count += 1
            if count < 4: 
                new_grid[n][0] = 0
                result += 1
        # middle columns
        for i in range(1, len(data[0])-1):
            if data[n][i]:
                count = -1 # self doesn't count
                for j in range(3):
                    if data[n-1][i-1+j]: count += 1
                    if data[n][i-1+j]: count += 1
                    if data[n+1][i-1+j]: count += 1
                if count < 4: 
                    new_grid[n][i] = 0
                    result += 1
        # last column
        if data[n][-1]: 
            count = -1 # self doesn't count
            for j in range(2):
                if data[n-1][-1-j]: count += 1
                if data[n][-1-j]: count += 1
                if data[n+1][-1-j]: count += 1
            if count < 4: 
                new_grid[n][-1] = 0
                result += 1
    # middle rows ------------------------------
    
    # last row ------------------------------
    # first column
    if data[-1][0]: 
        new_grid[-1][0] = 0
        result += 1
    # middle columns
    for i in range(1, len(data[0])-1):
        if data[-1][i]:
            count = -1 # self doesn't count
            for j in range(3):
                if data[-2][i-1+j]: count += 1
                if data[-1][i-1+j]: count += 1
            if count < 4: 
                new_grid[-1][i] = 0
                result += 1
    # last column
    if data[-1][-1]: 
        new_grid[-1][-1] = 0
        result += 1
    # last row ------------------------------
    return result, new_grid

with open('4/input.txt', 'r') as file:
    data = [x for x in file.read().split('\n')]
    data = [[1 if c in ('@', 'x') else 0 for c in row] for row in data]
    result = 0
    new_grid = data
    while True:
        add, new_grid = count_remove(new_grid)
        result += add
        if add == 0:
            break

    print(result)
