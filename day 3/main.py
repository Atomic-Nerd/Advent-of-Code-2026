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

            print (f"    Checking for diagonal squares...")
            for search_row in range(row+1, len(map)):
                for search_col in range(col+1, len(map[search_row])):
                    if map[search_row][search_col] == "#":
                        yDistance = search_row - row
                        xDistance = search_col - col

                        print(f"    Next tree found at ({search_row}, {search_col}), xDistance: {xDistance}, yDistance: {yDistance}")

                        # the other two corners: rotate the edge (yDistance, xDistance) by 90 degrees
                        row3 = row + xDistance
                        col3 = col - yDistance
                        row4 = search_row + xDistance
                        col4 = search_col - yDistance

                        print(f"        Checking for square between: ({row}, {col}) || ({search_row}, {search_col}) || ({row3}, {col3}) || ({row4}, {col4})")

                        # explicit bounds check, because negative indexes wrap around in Python
                        if (0 <= row3 < len(map) and 0 <= col3 < len(map[row3]) and
                            0 <= row4 < len(map) and 0 <= col4 < len(map[row4])):
                            if map[row3][col3] == "#" and map[row4][col4] == "#":
                                squares += 1
                                print(f"            Square found! total squares: {squares}")
                        else:
                            print (f"            Out of bounds...")


print (f"\nTotal squares found: {squares}")