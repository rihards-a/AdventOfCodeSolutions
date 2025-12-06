with open('5/input.txt', 'r') as file:
    ranges,ids = file.read().split('\n\n')
    ranges = [x.split('-') for x in ranges.split('\n')]
    ranges.sort(key=lambda v: int(v[0])) # sort by start value
    ids = sorted([int(x) for x in ids.split('\n')])
    result = 0
    
    i = 0
    for r in ranges:
        start, end = int(r[0]), int(r[1])
        # skip ids strictly before this range
        while i < len(ids) and ids[i] < start:
            i += 1
        while i < len(ids) and ids[i] <= end:
            result += 1
            i += 1
        if i >= len(ids): break        

    print(result)
