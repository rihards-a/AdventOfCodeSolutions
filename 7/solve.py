with open('7/input.txt', 'r') as file:
    rows = [x for x in file.read().splitlines()]
    result = 0
    length = len(rows[0])
    beams = [0] * length
    beams[rows[0].find('S')] = 1

    for row in rows[1:]: 
        for i, c in enumerate(row):
            if c == '^' and beams[i]:
                result += 1
                beams[i] = 0
                if 0 < i: beams[i-1] = 1
                if i < length-1: beams[i+1] = 1

    print(beams)
    print(result)
