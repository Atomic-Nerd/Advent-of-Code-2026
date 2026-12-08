
class coord:
    def __init__(self,x,y):
        self.x = x
        self.y = y

with open('input.txt', 'r') as file:
    locations = [line.strip() for line in file]

coordinates = dict()
remaining = []

for location in locations:
    if "SHOVEL" in location:
        start = location 
    if "X" in location:
        giantX = location 

#First attempt to get every hardcoded coordinate
for location in locations:
    if "at" in location:

        split = location.split(" ")
        name = split[0]

        temp = split[3].split(",")

        x = int(temp[0])
        y = int(temp[1])

        coordinates[name] = coord(x,y)
    else:
        remaining.append(location)

print (f"Number of coordinates are: {len(coordinates)}")
print (f"Start: {start}")
print (f"X: {giantX}")

lastLength = -999
while len(remaining) != lastLength:
    print (f"\nResurively checking...\nLength of coordinates: {len(coordinates)}\nLength of remaining: {len(remaining)}")
    newRemaining = list()
    lastLength = len(remaining)

    for location in remaining:
        if "between" in location: 

            split = location.split(" ")
            name = split[0]

            A = split[3]
            B = split[5]

            if A in coordinates and B in coordinates:
                objA = coordinates[A]
                objB = coordinates[B]

                coordinates[name] = coord((objA.x+objB.x)/2,(objA.y+objB.y)/2)
            else:
                newRemaining.append(location)

        if "from" in location:

            split = location.split(" ")
            name = split[0]

            A = split[2]
            B = split[4]

            fromX = int(A.split(",")[0])
            fromY = int(A.split(",")[1])

            if B in coordinates:
                objB = coordinates[B]
                coordinates[name] = coord(objB.x+fromX,objB.y+fromY)
            else:
                newRemaining.append(location)

    remaining = newRemaining
    print (f"New coordinates found: {lastLength-len(remaining)}")

print (f"\nResursion stopped, length of remaining didnt decrease during iteration...")

locationsDict = dict()

for location in locations:
    name = location.split(" ")[0]
    locationsDict[name] = location 

requiredLocations = []
visited = list()

def countRequiredLocations(instruction):
    split = instruction.split(" ")
    name = split[0]

    if name in visited:
        return
    
    if "at" in instruction:
        if name not in requiredLocations:
            requiredLocations.append(name)
        return
    
    else:
        if "between" in instruction:

            A = split[3]
            B = split[5]

            if name not in requiredLocations:
                requiredLocations.append(name)

            countRequiredLocations(locationsDict[A])
            countRequiredLocations(locationsDict[B])

        if "from" in instruction:

            A = split[4]

            if name not in requiredLocations:
                requiredLocations.append(name)

            countRequiredLocations(locationsDict[A])

countRequiredLocations(start)

print (f"\nTotal required instructions to get to SHOVEL are: {len(requiredLocations)}")
overlap = len(set(coordinates.keys()) & set(requiredLocations))
print (f"Overlap between known and required is: {overlap}\n")

print (f"{start}: {round(coordinates["FQ"].x+coordinates["MKWTSB"].x)//2,round(coordinates["FQ"].y+coordinates["MKWTSB"].y)//2}")