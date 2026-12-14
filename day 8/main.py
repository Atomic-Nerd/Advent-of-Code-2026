testSeed = "abcde"
testPassStart = 60
testPassLength = 8

seed = "fgncvprw"
passStart = 1529
partTwoPassStart = 100000000001529
passLength = 16

string = seed 

step = 1 
targetLength = passStart + passLength

while len(string) < targetLength:

    startIndex = step-1 

    substring = string[startIndex:startIndex+step]

    string += substring[::-1]

    step += 1

    # Progress indicator
    progress = min(100, len(string) / targetLength * 100)
    print(f"\rProgress: {progress:.2f}%", end="", flush=True)

print (f"\nPassword is: {string[passStart-1:passStart-1+passLength]}")