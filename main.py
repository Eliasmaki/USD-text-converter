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


root = tk.Tk("USD text")
root.geometry("200x100")

label = tk.Label(root, text="USD text converter")
button = tk.Button(root, text="enable", command=lambda: enable(), bg="red")

label.pack()
button.pack()

root.mainloop()