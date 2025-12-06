with open('4/input.txt', 'r') as file:
    data = [x for x in file.read().split('\n')]
    data = [[1 if c in ('@', 'x') else 0 for c in row] for row in data]
    result = 0
    # first row ------------------------------
    # first column
    if data[0][0]: result += 1
    # middle columns
    for i in range(1, len(data[0])-1):
        if data[0][i]:
            count = -1 # self doesn't count
            for j in range(3):
                if data[1][i-1+j]: count += 1
                if data[0][i-1+j]: count += 1
            if count < 4: result += 1
    # last column
    if data[0][-1]: result += 1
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
            if count < 4: result += 1
        # middle columns
        for i in range(1, len(data[0])-1):
            if data[n][i]:
                count = -1 # self doesn't count
                for j in range(3):
                    if data[n-1][i-1+j]: count += 1
                    if data[n][i-1+j]: count += 1
                    if data[n+1][i-1+j]: count += 1
                if count < 4: result += 1
        # last column
        if data[n][-1]: 
            count = -1 # self doesn't count
            for j in range(2):
                if data[n-1][-1-j]: count += 1
                if data[n][-1-j]: count += 1
                if data[n+1][-1-j]: count += 1
            if count < 4: result += 1
    # middle rows ------------------------------
    
    # last row ------------------------------
    # first column
    if data[-1][0]: result += 1
    # middle columns
    for i in range(1, len(data[0])-1):
        if data[-1][i]:
            count = -1 # self doesn't count
            for j in range(3):
                if data[-2][i-1+j]: count += 1
                if data[-1][i-1+j]: count += 1
            if count < 4: result += 1
    # last column
    if data[-1][-1]: result += 1
    # last row ------------------------------
    print(result)
