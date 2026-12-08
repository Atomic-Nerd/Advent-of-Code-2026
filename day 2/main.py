with open("input.txt", "r", encoding="utf-8") as file:
	program = file.read()

map = {
	"r" : program.count("r"),
	"v" : program.count("v"),
	"b" : program.count("b"),
	"g" : program.count("g"),
	"y" : program.count("y"),
	"o" : program.count("o")
}

path = "roygbv"
test = "vrvbvg"
# 		rvvvbg

test_map = {
	"r" : test.count("r"),
	"v" : test.count("v"),
	"b" : test.count("b"),
	"g" : test.count("g"),
	"y" : test.count("y"),
	"o" : test.count("o")
}

goal = program[0]
steps = 0 

while program != "": 
	
	steps += 1 
	index = steps % 6 

	if path[index] == goal: 
		program = program[1:]
		if program:
			goal = program[0]

print (f"normal steps: {steps}\n")

program = "".join([key*val for key, val in map.items()])
goal = program[0]
steps = 0 

while program != "": 
	
	steps += 1 
	index = steps % 6 

	if path[index] == goal: 
		program = program[1:]
		if program:
			goal = program[0]

print (f"efficient steps: {steps}\n")
