with open("input.txt", "r", encoding="utf-8") as file:
	IDs = file.read().splitlines()

hasmap = dict()

for ID in IDs:
	if ID in hasmap:
		hasmap[ID] += 1
	else:
		hasmap[ID] = 1

maxID = max(hasmap, key=hasmap.get)
secondMaxID = max((k for k in hasmap if k != maxID), key=hasmap.get)
thirdMaxID = max((k for k in hasmap if k != maxID and k != secondMaxID), key=hasmap.get)

print(int(maxID)*int(secondMaxID)*int(thirdMaxID))

minID = min(hasmap, key=hasmap.get)
secondMinID = min((k for k in hasmap if k != minID), key=hasmap.get)
thirdMinID = min((k for k in hasmap if k != minID and k != secondMinID), key=hasmap.get)

print(int(minID)*int(secondMinID)*int(thirdMinID))
