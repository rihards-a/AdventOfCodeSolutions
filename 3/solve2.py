with open('3/input.txt', 'r') as file:
    data = [ x for x in file.read().split('\n') ]
    result = 0
    for cell in data:
        n = [0 for _ in range(12)]
        for d in cell[:-12]:
            d = int(d)
            for i in range(12):
                if d > n[i]: # new max
                    n[i] = d
                    for j in range(i+1,12): # clear out old values
                        n[j] = 0
                    break
        for i in range(12):
            d = int(cell[-12+i])
            for i in range(i, 12):
                if d > n[i]: # new max
                    n[i] = d
                    for j in range(i+1,12): # clear out old values
                        n[j] = 0
                    break
        result += int("".join([str(x) for x in n]))
    print(result)
