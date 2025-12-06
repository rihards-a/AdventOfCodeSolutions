with open('input.txt', 'r') as file:
    data = [x.split('-') for x in file.read().split(',')]
    result = 0
    for r in data:
        while True:
            length = len(str(r[0]))
            if length % 2 == 1: # skip over odd lengths
                length += 1 # make even
                r[0] = 10**(length-1) # jump to next even length
            first_half = str(r[0])[:length//2]
            second_half = str(r[0])[length//2:]
            if first_half < second_half: # case of 123124 -> can't make it 123123, so need to 124124
                first_half = str(int(first_half) + 1)
            r[0] = int(first_half + first_half)
            if int(r[0]) < int(r[1])+1:
                result += r[0]
                newhalf = str(int(first_half) + 1)
                r[0] = int(newhalf + newhalf)
            else:
                break
    print(result)
