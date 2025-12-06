with open('3/input.txt', 'r') as file:
    data = [ x for x in file.read().split('\n') ]
    result = 0
    for cell in data:
        n1 = 0
        n2 = 0
        for d in cell[:-1]:
            d = int(d)
            if d > n1:
                n1 = d
                n2 = 0
            elif d > n2:
                n2 = d
        last_d = int(cell[-1])
        if last_d > n2: n2 = last_d
        print(int(str(n1) + str(n2)))
        result += int(str(n1) + str(n2))
    print(result)
