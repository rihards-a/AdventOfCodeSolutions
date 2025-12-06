with open('5/input.txt', 'r') as file:
    ranges,ids = file.read().split('\n\n')
    ranges = [x.split('-') for x in ranges.split('\n')]
    ranges.sort(key=lambda v: int(v[0])) # sort by start value
    ids = sorted([int(x) for x in ids.split('\n')])
    result = 0
    
    smallest = 0                                    # 12 from first loop
    for r in ranges:
        start, end = int(r[0]), int(r[1])           # 10, 14
        if end < smallest: continue  
        if start < smallest: start = smallest       # 10 < 12 -> 12
        result += end - start + 1                   # 14-12+1 = 3, the end is inclusive 12,13,14
        smallest = end + 1                          # 15 for next loop, don't want to double count

    # easier task2 than task1
    print(result)
