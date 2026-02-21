import keyboard
import tkinter as tk
from pyperclip import paste
from time import sleep

# Defines window
root = tk.Tk("USD text")
root.geometry("200x100")
root.title("USD text converter")


# Variable to see if converter is on
enabled = False

# Variable to see if hotkey is active
hotkeyon = True
button1: tk.Button


button2: tk.Button


# Funcion for UI button to enable and disable converter
def enable_converter():
    global enabled
    global button1
    if enabled:
        enabled = False
        button1.configure(text="ENABLE", bg="red")
    else:
        enabled = True
        button1.configure(text="DISABLE", bg="green")

# Function for UI button to decide if text is converted after every letter or only with hotkey
def enable_hotkey():
    global hotkeyon
    global button2
    if hotkeyon:
        hotkeyon = False
        button2.configure(text="every letter")
        keyboard.remove_all_hotkeys()
    else:
        hotkeyon = True
        button2.configure(text="With hotkey (ctrl + <)")
        keyboard.add_hotkey("ctrl + <", lambda: getInput())
    
# Gets user input, passes it to usd text convert function and then writes the converted text
def getInput():
    global hotkeyon
    global enabled
    print("Hotkey pressed")
    if hotkeyon and enabled:
        keyboard.press_and_release("ctrl + a")
        sleep(0.1)
        keyboard.press_and_release("ctrl + c")
        sleep(0.1)
        keyboard.press_and_release("backspace")
        text = paste()
        newtext = usdconvert(text)
        keyboard.write(newtext)
        

# Adds hotkey to convert all text
keyboard.add_hotkey("ctrl + <", lambda: getInput())

# Function to convert string upside down
def usdconvert(string: str):
    """Converts all letters in a string upside down"""
    letterlist = []

    # Loops through the string and changes every letter
    for letter in reversed(string):
        match letter:
            case "A": newletter = "∀"
            case "a": newletter = "ɐ"
            case "B": newletter = "q"
            case "b": newletter = "q"
            case "C": newletter = "Ɔ"
            case "c": newletter = "ɔ"
            case "D": newletter = "p"
            case "d": newletter = "p"
            case "E": newletter = "Ǝ"
            case "e": newletter = "ǝ"
            case "F": newletter = "Ⅎ"
            case "f": newletter = "ɟ"
            case "G": newletter = "פ"
            case "g": newletter = "ƃ"
            case "h": newletter = "ɥ"
            case "i": newletter = "ᴉ"
            case "J": newletter = "ſ"
            case "j": newletter = "ɾ"
            case "K": newletter = "ʞ"
            case "k": newletter = "ʞ"
            case "L": newletter = "˥"
            case "M": newletter = "W"
            case "m": newletter = "ɯ"
            case "n": newletter = "u"
            case "P": newletter = "Ԁ"
            case "p": newletter = "d"
            case "q": newletter = "b"
            case "R": newletter = "ɹ"
            case "r": newletter = "ɹ"
            case "T": newletter = "┴"
            case "t": newletter = "ʇ"
            case "U": newletter = "∩"
            case "u": newletter = "n"
            case "V": newletter = "Λ"
            case "v": newletter = "ʌ"
            case "W": newletter = "M"
            case "w": newletter = "ʍ"
            case "Y": newletter = "⅄"
            case "y": newletter = "ʎ"
            case "Ä": newletter = "∀"
            case "ä": newletter = "ɐ"
            case "Ö": newletter = "O"
            case "o": newletter = "o"
            case ".": newletter = "˙"
            case "?": newletter = "¿"
            case "!": newletter = "i"
            case ",": newletter = "'"
            case _: newletter = letter

        letterlist.append(newletter)
        newstring = "".join(letterlist)
    return newstring


# Defines UI elements
label = tk.Label(root, text="USD text converter")
button1 = tk.Button(root, text="ENABLE", command=lambda: enable_converter(), bg="red")
button2 = tk.Button(root, text="With hotkey (ctrl + <)", command=lambda: enable_hotkey())

label.pack()
button1.pack()
button2.pack()


root.mainloop()