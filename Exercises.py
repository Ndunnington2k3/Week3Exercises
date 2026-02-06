# For one of the examples, which I will paste here and comment out:
#def print_twice(string):
#    print(cat)
#    print(cat)
#"cat" is not in parentheses, and defining it as a string up top does nothing. It's calling a function called cat that doesn't exist.

#Exercise 1:
#This is the function that ChatGPT spat out without a for loop:
def repeat(text, times):
    print((text + "\n") * times, end="")

repeat("Hello World", 3)

#Exercise 2:

def print_right(text):
    spaces = 40 - len(text)
    print(" " * spaces + text)

print_right("Hello World")
print("")
#hmmm

#repeat({print_right}("Hello World"), 3)
#^Leaving this here as a mark of curiosity but it doesn't work. LOL. Repeat expects a string, not a function.

repeat(" " * (40 - len("Hello World")) + "Hello World", 3)
#Not as pretty as I'd have liked but I was curious.
#ANYWAYS

#Exercise 3
def triangle(character, height):
    for x in range(height):
        print(character*(x + 1))

triangle("1", 5)
print("")

def rectangle(character, width, height):
    for x in range(height):
        print(character * width)
#I overthought this for a good while. I was trying to use line interrupts to get it to keep going. Bad idea.
#As it turns out I can just tell it to repeat itself according to the height and it will.

rectangle("2", 5, 6)
print("")

#99 Bottles!

def bottles(number):
    if number == 1:
        return "1 bottle"
    else:
        return f"{number} bottles"
#^Surely I won't forget that I wrote this!
def bottle_verse(number):
    print(f"{bottles(number)} of beer on the wall")
    print(f"{bottles(number)} of beer")
    print("Take one down, pass it around")
    print(f"{bottles(number-1)} of beer on the wall")

#I had a bug that took me too long to figure out. It said "bottles" twice.
#I forgot I wrote the grammatical number checker up above that printed the word for itself.

for number in range(99, 0, -1):
    bottle_verse(number)
    print()
