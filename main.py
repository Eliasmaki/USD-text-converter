import keyboard
import tkinter as tk

enabled = False
button: tk.Button

def enable():
    global enabled
    global button
    if enabled == False:
        enabled = True
        button.destroy()
        button = tk.Button(root, text="DISABLE", command=lambda: enable(), bg="green")
        button.pack()
    else:
        enabled = False
        button.destroy()
        button = tk.Button(root, text="ENABLE", command=lambda: enable(), bg="red")
        button.pack()

def usdconvert(string: str):
    letterlist = []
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

print(usdconvert("moikkavaankaikkI"))

root = tk.Tk("USD text")
root.geometry("200x100")

label = tk.Label(root, text="USD text converter")
button = tk.Button(root, text="enable", command=lambda: enable(), bg="red")

label.pack()
button.pack()

root.mainloop()