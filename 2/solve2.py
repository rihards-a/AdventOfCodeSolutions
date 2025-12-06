from math import prod
from itertools import combinations

def prime_factors(n):
    factors = [1] # yes, we're including 1
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors

def all_products_mapped(lst):
    total = prod(lst)
    out = set()
    outcheck = set()
    n = len(lst)
    for r in range(1, n + 1):
        for combo in combinations(lst, r):
            y = prod(combo)
            if total % y != 0: break # not an integer
            x = total // y
            if (x in outcheck) or (y in outcheck): continue # already have it
            out.add((x, y))
            outcheck.add(x)
            outcheck.add(y)
    return sorted(out)

with open('input.txt', 'r') as file:
    data = [x.split('-') for x in file.read().split(',')]
    result = 0
    for r in data:
        while True:
            length = len(str(r[0]))
            if length == 1: 
                r[0] = int(r[0]) + 1
                continue
            factors = prime_factors(length)
            # check all the patterns that can arise from the factors of length
            found = False
            for x, y in all_products_mapped(factors): # VERY SLOW APPROACH
                if found: break
                # case where pattern can form only from one digit repeating
                if x == length or y == length:
                    last = str(r[0])[0]
                    for ch in str(r[0])[1:]:
                        if ch != last: break
                    else:
                        print(int(r[0]), 'single digit repeat')
                        result += int(r[0])
                        found = True
                else:
                    for l in (x, y):
                        if found: break
                        first_pattern = str(r[0])[:l]
                        matching = True
                        for i in range(l,len(str(r[0])),l):
                            pattern = str(r[0])[i:i+l]
                            if pattern != first_pattern: 
                                matching = False
                                break
                        if matching:
                            result += int(r[0])
                            found = True
            if int(r[0]) > int(r[1]): break
            r[0] = int(r[0]) + 1
    print(result)

