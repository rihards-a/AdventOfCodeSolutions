from math import prod

with open('6/input.txt', 'r') as file:
    rows = file.read().splitlines()
    result = 0

    sign = ''
    no_num = True # just passed the separator column, applies to start
    nums = []
    for ch in range(len(rows[0])):
        crnt_n = ''
        all_space = True
        if no_num: # previous numbers have been consumed
            no_num = False
            if sign == '+': result += sum(nums)
            elif nums: result += prod(nums)
            # print(nums, result, sign)
            sign = rows[-1][ch]
            nums = []
        for n in range(len(rows)-1):
            n = rows[n][ch]
            if n != ' ':
                crnt_n += n
                all_space = False
        if all_space: no_num = True # is separator column
        else: nums.append(int(crnt_n))
    # last section of numbers separately because doesn't end with a separator column
    if sign == '+': result += sum(nums)
    elif nums: result += prod(nums)
    # print(nums, result, sign)
    print(result)
