with open("input.txt", "r", encoding="utf-8") as file:
    input = file.read().splitlines()

instructions = 0 

def shortest_repeating_unit(s: str) -> str:
    n = len(s)
    if n == 0:
        return ""
    fail = [0] * n          
    k = 0
    for i in range(1, n):
        while k and s[i] != s[k]:
            k = fail[k - 1]
        if s[i] == s[k]:
            k += 1
        fail[i] = k
    return s[: n - fail[-1]]

chars = ["r","o","y","g","b","v"]
memory = dict()

for i in range(len(input)):

    pattern = input[i]

    if pattern in memory:
        instructions += memory[pattern]
        continue 
    else:
        memory[pattern] = 0

    print (f"\n----------------------- Pattern: {pattern} -----------------------")
    print (f"Progress: {i+1}/{len(input)}")
    shortest = 99

    indexs = []

    for i in range(len(pattern)):
        if pattern[i] == "?":
            indexs.append(i)

    #brute force search for all combinations of the pattern

    for i in range(6**len(indexs)):
        temp_pattern = list(pattern)
        temp_i = i

        for index in indexs:
            temp_pattern[index] = chars[temp_i % 6]
            temp_i //= 6

        temp_pattern = "".join(temp_pattern)

        shortest = min(shortest, len(shortest_repeating_unit(temp_pattern)))

        if shortest == 1:
            break
        
    print(f"Shortest repeating unit for {pattern}: {shortest}")
    memory[pattern] = shortest
    instructions += shortest

print (f"\nTotal instructions: {instructions}")