with open('test_input.txt', 'r') as file:
    lines = [line.strip() for line in file]

maze = []

for line in lines:
    maze.append(list(line))

xDimension = len(maze[0])
yDimension = len(maze)

print (f"Dimensions of the maze: {xDimension} x {yDimension}")

maze[0][0] = 'F'
maze[0][xDimension - 1] = '7'
maze[yDimension - 1][0] = 'L'
maze[yDimension - 1][xDimension - 1] = 'J'

#Remember to add this logic
    
class Coordinate:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def inverse(self):
        return Coordinate(-self.x, -self.y)

class TileNeighbours:
    def __init__(self, neighbourA, neighbourB):
        self.neighbours = [neighbourA, neighbourB]

directions = {
    "above": Coordinate(0, -1),
    "below": Coordinate(0, 1),
    "left": Coordinate(-1, 0),
    "right": Coordinate(1, 0)
}

tiles = {
    "F" : TileNeighbours(directions["below"], directions["right"]),
    "7" : TileNeighbours(directions["below"], directions["left"]),
    "L" : TileNeighbours(directions["above"], directions["right"]),
    "J" : TileNeighbours(directions["above"], directions["left"]),
    "|" : TileNeighbours(directions["above"], directions["below"]),
    "-" : TileNeighbours(directions["left"], directions["right"]),
}

possibleDirections = {
    "above" : ["F", "7", "|"],
    "below" : ["L", "J", "|"],
    "left" : ["7", "J", "-"],
    "right" : ["F", "L", "-"]
}

def overlap(dir1, dir2):
    (result,) = set(possibleDirections[dir1]) & set(possibleDirections[dir2])
    return result

directionNames = {
    (0, -1) : "above",
    (0, 1) : "below",
    (-1, 0) : "left",
    (1, 0) : "right"
}

oldGrid = []

while oldGrid != maze:
    oldGrid = [row.copy() for row in maze]

    for row in range(yDimension):
        for col in range(xDimension):

            currentTile = maze[row][col]
            
            if currentTile == '#' or currentTile == '.':
                continue
            else:
                possbileNeighbours = tiles[currentTile]

                print ("=================================================")
                print (f"\nCurrent tile: {currentTile} at ({row}, {col}), Possible neighbours: {[directionNames[(neighbour.x, neighbour.y)] for neighbour in possbileNeighbours.neighbours]}\n")

                for neighbour in possbileNeighbours.neighbours:

                    neighbourCoordinate = Coordinate(col + neighbour.x, row + neighbour.y)
                    neighbourTile = maze[neighbourCoordinate.y][neighbourCoordinate.x]

                    if neighbourTile == '.':

                        comingFrom = neighbour.inverse()
                        comingFromDirection = directionNames[(comingFrom.x, comingFrom.y)]

                        tempPossibleDirections = list(possibleDirections)
                        tempPossibleDirections.remove(comingFromDirection)

                        print (f"\nChecking Neighbouring tile at ({row + neighbour.y}, {col + neighbour.x}), Coming from: {comingFromDirection}, Possible directions: {tempPossibleDirections}\n")

                        possibleNeighbourTiles = []

                        for direction in tempPossibleDirections:

                            checkingDirection = directions[direction]
                            checkingCoordinate = Coordinate(neighbourCoordinate.x + checkingDirection.x, neighbourCoordinate.y + checkingDirection.y)

                            tempComingFrom = checkingDirection.inverse()
                            tempComingFromDirection = directionNames[(tempComingFrom.x, tempComingFrom.y)]

                            if checkingCoordinate.x < 0 or checkingCoordinate.x >= xDimension or checkingCoordinate.y < 0 or checkingCoordinate.y >= yDimension:
                                #Out of bounds
                                continue 

                            checkingTile = maze[checkingCoordinate.y][checkingCoordinate.x]
                            print (f"Checking tile at ({checkingCoordinate.y}, {checkingCoordinate.x}) with tile: {checkingTile}, from direction: {tempComingFromDirection}")

                            if checkingTile == '.':
                                possibleNeighbourTiles.append((checkingCoordinate, direction))
                                
                            if checkingTile == "#":
                                #Hit a wall
                                continue 

                            if checkingTile in possibleDirections[tempComingFromDirection]:
                                
                                maze[neighbourCoordinate.y][neighbourCoordinate.x] = overlap(comingFromDirection, direction)
                                possibleNeighbourTiles = []
                                print (f"Only one possible neighbour tile found at ({neighbourCoordinate.y}, {neighbourCoordinate.x}) with direction: {direction}, Placing tile: {maze[neighbourCoordinate.y][neighbourCoordinate.x]}")
                                break
                                
                        if len(possibleNeighbourTiles) == 1:
                            maze[neighbourCoordinate.y][neighbourCoordinate.x] = overlap(comingFromDirection, possibleNeighbourTiles[0][1])

                            print (f"Only one possible neighbour tile found at ({possibleNeighbourTiles[0][0].y}, {possibleNeighbourTiles[0][0].x}) with direction: {possibleNeighbourTiles[0][1]}, Placing tile: {maze[neighbourCoordinate.y][neighbourCoordinate.x]}")

print (f"No more changes can be made to the maze, printing final maze:\n")

for row in maze:
    print ("".join(row))