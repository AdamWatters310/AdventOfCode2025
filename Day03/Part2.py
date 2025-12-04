lines = open("input2.txt").read().splitlines()

total = 0
for line in lines:
    start = 0
    newStart = 0
    digits = []
    currentDigit = 0
    while len(digits) < 12:
        for i in range(start, len(line) - (11-len(digits))):
            if int(line[i]) > currentDigit:
                currentDigit = int(line[i])
                newStart = i+1
        start = newStart
        digits.append(currentDigit)
        currentDigit = 0
    digits = [str(d) for d in digits]
    total += int("".join(digits))
print(total)