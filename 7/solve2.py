from functools import lru_cache

def recursive_split_counter(rows, length, col):
    @lru_cache
    def rec(row, col):
        if row == length - 1: return 1 # reached the end
        next_row = rows[row]
        if next_row[col] == '^':
            total = 0
            if col > 0:
                total += rec(row + 1, col - 1)
            if col < length - 1:
                total += rec(row + 1, col + 1)
            return total
        # otherwise the beam continues straight down
        return rec(row + 1, col)
    return rec(0, col)

with open('7/input.txt', 'r') as file:
    rows = [x for x in file.read().splitlines()]
    result = 0
    length = len(rows[0])
    beam_index = rows[0].find('S')

    result = recursive_split_counter(rows[1:], length, beam_index)

    print(result)
