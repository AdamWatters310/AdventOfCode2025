input = open("input2.txt").read().splitlines()

dial = 50
output = 0
for line in input:
    dir = line[0]
    val = int(line[1:])
    if dir == 'L':
        val *= -1
    dial += val
    dial %= 100
    if dial == 0:
        output += 1

print(output)