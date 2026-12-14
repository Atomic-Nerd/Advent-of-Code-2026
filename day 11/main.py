with open('input.txt', 'r') as file:
    lines = [line.strip() for line in file]

acc = 2026 

def processRegister(value1, operator, value2):

    value1 = acc if value1 == "acc" else int(value1)
    value2 = acc if value2 == "acc" else int(value2)

    if operator == "+":

        return value1 + value2

    elif operator == "-":

        return value1 - value2 

for line in lines:
    split = line.split(" ")

    if len(split) == 5:
        
        acc = processRegister(split[2],split[3],split[4])

    else:

        conditionOne = acc if split[6] == "acc" else int(split[6])
        conditionTwo = acc if split[8] == "acc" else int(split[8])

        operator = split[7]

        if operator == ">":

            if conditionOne > conditionTwo: 

                acc = processRegister(split[2],split[3],split[4])

        elif operator == "<":

            if conditionOne < conditionTwo:

                acc = processRegister(split[2],split[3],split[4])

print (f"Final value stored in accumulator was: {acc}")