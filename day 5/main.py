def pressButton(display, button):
    if "*" in button:
        #multiply display by number
        number = int(button[2])
        display = str (int(display) * number)

    elif "/" in button:
        #divide display by number and round down
        number = int(button[2])
        display = str (int(display) // number)

    elif "oct" in button:

        display = oct(int(display))[2:]

    elif "->" in button:
        #Replace all instances of old number with new number
        old = button[1]
        new = button[4]

        return str(int(display.replace(old, new)))

    elif "bksp" in button:
        #remove last digit of display
        if len(display) == 1:
            display = "0"
        else:
            display = display[:-1]
         
    elif len(button) == 3:
        #Append number to display, or replace if display is 0
        number = button[1]
        if display == "0":
            display = number
        else:
            display += number

    return display
    
with open('input.txt', 'r') as file:
    buttons = file.readline().strip()

steps = buttons.split(" ")
total = 0 
numbers = set()

for a in steps:
    d1 = pressButton("0", a)
    numbers.add(d1)
    for b in steps:
        d2 = pressButton(d1, b)
        numbers.add(d2)
        for c in steps:
            numbers.add(pressButton(d2, c))

print(sum(int(n) for n in numbers))