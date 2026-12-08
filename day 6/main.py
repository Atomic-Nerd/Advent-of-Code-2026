import math 

with open('input.txt', 'r') as file:
    instructions = [line.strip() for line in file]

lightsConnection = dict()

for instruction in instructions:

    ID = int(instruction.split("-")[0])

    connectors = [int(val) for val in instruction.split("-")[1].split(",")]

    if ID not in lightsConnection:
        lightsConnection[ID] = connectors
    else:
        for connector in connectors:
            if connector not in lightsConnection[ID]:
                lightsConnection[ID].append(connector)

    for connector in connectors:
        if connector not in lightsConnection:
            lightsConnection[connector] = [ID]
        else:
            if ID not in lightsConnection[connector]:
                lightsConnection[connector].append(ID)

numOfLights = len(lightsConnection.keys())

corner = 0
for light in lightsConnection:
    if len(lightsConnection[light]) == 2:
        if corner == 0:
            corner = light 
        print (f"Corner found: {light}, with connectors: {lightsConnection[light]}")

print (f"\nTop Corner is: {corner}, with connectors: {lightsConnection[corner]}\n")

current = corner
connectors = lightsConnection[current]

next = connectors[0]

grid = [[current, next]]
placed = [current,next]

start = True

#Just need to fill top row then it works
while len(connectors) != 1:
    start = False 

    for connector in connectors:
        #Issue here, I am removing current from neighbours. but when I get to neighbour, I dont remove neighbour from current because its already gone
        lightsConnection[connector].remove(current)

    current = next 
    connectors = lightsConnection[current]

    if len(connectors) == 2:
        #Go right 
        next = min(connectors, key=lambda k: len(lightsConnection[k]))

        grid[0].append(next)
        placed.append(next)
        
#Now fill below each ID row by row

xDimension = len(grid[0])
yDimension = int(numOfLights / xDimension)

print (f"EXPECTED GRID DIMENSIONS: {xDimension} x {yDimension}\n")

print("-".join(f"{x:04d}" for x in grid[0]))

for row in range(yDimension-1):
    grid.append([])

    for col in range(xDimension):
        current = grid[row][col]
        connectors = lightsConnection[current]

        temp = []
        for connector in connectors:
            if connector not in placed:
                temp.append(connector)

        lightsConnection[current] = temp

    for col in range(xDimension):
        current = grid[row][col]
        connectors = lightsConnection[current]

        below = lightsConnection[current][0]
        grid[row+1].append(below)
        placed.append(below)

    print("-".join(f"{x:04d}" for x in grid[row+1]))

print (f"\nACTUAL GRID DIMENSIONS: {len(grid)} x {len(grid[0])}\n")
print (f"Centre Value: {grid[20][20]}\n")

import math

def transform_point(original, transformed, D):
    A, B, C = original
    A2, B2, C2 = transformed

    # Find vectors AB and A'B'
    dx1 = B[0] - A[0]
    dy1 = B[1] - A[1]

    dx2 = B2[0] - A2[0]
    dy2 = B2[1] - A2[1]

    # Calculate scale
    scale = math.hypot(dx2, dy2) / math.hypot(dx1, dy1)

    # Calculate rotation
    angle1 = math.atan2(dy1, dx1)
    angle2 = math.atan2(dy2, dx2)
    rotation = angle2 - angle1

    # Calculate D relative to A
    dx = D[0] - A[0]
    dy = D[1] - A[1]

    # Apply rotation and scaling
    new_x = scale * (
        dx * math.cos(rotation) - dy * math.sin(rotation)
    )

    new_y = scale * (
        dx * math.sin(rotation) + dy * math.cos(rotation)
    )

    # Translate relative to A'
    return (A2[0] + new_x, A2[1] + new_y)

oneX = 0
oneY = 0
newOne = (47,30)

twoX = 0
twoY = 0
newTwo = (29,59)

threeX = 0
threeY = 0
newThree = (56,35)

goalX = 0
goalY = 0

for row in range(yDimension):
    for col in range(xDimension):
        val = grid[row][col]

        if val==1:
            oneX = col
            oneY = row
        elif val==2:
            twoX = col
            twoY = row 
        elif val==3:
            threeX = col
            threeY = row
        elif val==2026:
            goalX = col
            goalY = row

print (f"Original Points: 1: ({oneX},{oneY}), 2: ({twoX},{twoY}), 3: ({threeX},{threeY})")
print (f"Goal Point: ({goalX},{goalY})\n")

original = [
    (oneX, oneY),
    (twoX, twoY),
    (threeX, threeY)
]

transformed = [
    newOne,
    newTwo,
    newThree
]
D = (goalX, goalY)

print (transform_point(original, transformed, D))