lines = open("input2.txt").read().splitlines()

total = 0
for line in lines:
    start = 0
    end = 0
    firstDigit = 0
    lastDigit = 0
    for i in range(len(line)-1):
        if int(line[i]) > firstDigit:
            start = i
            firstDigit = int(line[i])
    for j in range(start+1, len(line)):
        if int(line[j]) > lastDigit:
            end = j
            lastDigit = int(line[j])
    total += firstDigit*10 + lastDigit
print(total)