class Room:
    def __init__(self):
        self.recursiveLayout = None
        self.mundaneLayout = None

    def setRecursive(self, recursiveLayout):
        self.recursiveLayout = recursiveLayout 

    def setMundane(self, mundaneLayout):
        self.mundaneLayout = mundaneLayout

    def displayRoom(self, roomType):

        tempRoom = self.recursiveLayout if roomType=="R" else self.mundaneLayout 

        for row in tempRoom:
            print ("".join(row))

rooms = dict()

with open('test_input.txt', 'r') as file:
    lines = [line.strip() for line in file]

readStatus = "Name"
currentRoom = None 

for line in lines:
    if line == "":
        if readStatus == "Recursive":
            if tempRoom:  # Ignore gap immediately after room name
                rooms[currentRoom].setRecursive(tempRoom)
                readStatus = "Mundane"
                tempRoom = []

        elif readStatus == "Mundane":
            if tempRoom:
                rooms[currentRoom].setMundane(tempRoom)
                readStatus = "Name"

        # Ignore extra blank lines while waiting for next room

    elif line.startswith("Room"):
        currentRoom = line[6]
        rooms[currentRoom] = Room()
        readStatus = "Recursive"
        tempRoom = []
        print(f"New room detected: Room {currentRoom}")

    else:
        tempRoom.append(list(line))

#Account for no line break at end of textfile
rooms[currentRoom].setMundane(tempRoom)

for room in rooms.keys():

    print (f"\nRoom: {room}\n")

    print (f"Recusrive Layout:")
    rooms[room].displayRoom("R")

    print (f"\nMundane Layout:")
    rooms[room].displayRoom("M")