with open("input.txt", "r", encoding="utf-8") as file:
    map = file.read().splitlines()

squares = 0
for row in range(len(map)):
    
    for col in range(len(map[row])):
        
        if map[row][col] == "#":

            print(f"Tree found at row {row}, column {col}, checking for square...")
            
            for search_col in range(col+1, len(map[row])):
                if map[row][search_col] == "#":
                    distance = search_col - col
                    print(f"    Next tree found at row {row}, column {search_col}, distance: {distance}")

                    try:
                        print(f"        Checking for square, distance {distance}, between: ({row}, {col}) || ({row}, {search_col}) || ({row+distance}, {col}) || ({row+distance}, {search_col})")
                        if map[row+distance][col] == "#" and map[row+distance][search_col] == "#":
                            squares += 1
                            print(f"            Square found! total squares: {squares}")
                    except:
                        print (f"            Out of bounds...")

print (f"\nTotal squares found: {squares}")