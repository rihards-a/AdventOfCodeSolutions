with open('6/input.txt', 'r') as file:
    rows = [x.split() for x in file.read().splitlines()]
    rows[:-1] = [[int(y) for y in x] for x in rows[:-1]] # change to int types
    result = 0
    
    for col in range(len(rows[0])):
        sign = rows[-1][col]
        res = rows[0][col]
        for row in range(1, len(rows)-1):
            if sign == '+': res += rows[row][col]
            else: res *= rows[row][col]
        result += res

    print(result)
