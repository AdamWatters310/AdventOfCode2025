import re

ranges = open("input2.txt").read().split(",")

searchregexOld = r"^\d*(\d)\1+\d*$"
searchregex = r"^(\d+)\1+$"
def isValid(num):
    res = re.match(searchregex, num)
    if res:
        return False
    return True

result = 0

for range in ranges:
    start, end = range.split("-")
    start = int(start)
    end = int(end)
    while start <= end:
        if not isValid(str(start)):
            result += start
        start += 1

print(result)
