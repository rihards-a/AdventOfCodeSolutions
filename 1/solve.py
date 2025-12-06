with open('input.txt', 'r') as file:
    data = [ln.strip() for ln in file if ln.strip()]
    result = 0
    counter = 50
    for line in data:
        number = int(line[1:])
        number = number if line[0] == 'R' else -number

        s = counter                  # start (0..99)
        e = s + number               # unwrapped end (can be negative or >99)

        if number > 0:
            result += e // 100 # - s // 100 is unnecessary because s < 100
        elif number < 0:
            result += (s - 1) // 100 - (e - 1) // 100 # (s - 1) // 100 -> if start 0 then no click counted ; (e - 1) // 100 -> if end 100 then 2 clicks counted
            # these cannot be combined bc of integer floor division 55+55//100 = 1 but 55//100+55//100 = 0

        counter = e % 100

    print(result)
'''
    # second solution counting 'clicks' when passing 0
    numbers = []
    for line in data:
        number = int(line[1:])
        # mod 100 and count those clicks here
        if number > 99: 
            result += number // 100
            number = number % 100
        if line[0] == 'R': numbers.append(number)
        else: numbers.append(-number)
    for num in numbers:
        counter += num
        if counter > 99 or counter < 0: # passed zero
            result += 1
            counter = counter % 100
        if counter == 0: # this may overcount from the mod 100 done above
            result += 1
    print(result)
'''
'''
    # first solution using modulo
    for line in data:
        number = int(line[1:]) % 100
        if line[0] == 'R': numbers.append(number)
        else: numbers.append(-number + 100)
    result = 0
    counter = 50
    for num in numbers:
        counter += num
        counter %= 100
        if counter == 0:
            result += 1
    print(result)
'''