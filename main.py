import tkinter
import random

window = tkinter.Tk()
window.title("Randomizer")
window.geometry("300x200")
window.resizable(False, False)

Entry1 = tkinter.Entry(window, font = ("Arial", 14) )
Entry1.place(x = 40, y = 20)

Entry2 = tkinter.Entry(window, font = ("Arial", 14) )
Entry2.place(x = 40, y = 60)

Entry3 = tkinter.Entry(window, font = ("Arial", 14) )
Entry3.place(x = 40, y = 150)

def rger():
    number1 = int(Entry1.get())
    number2 = int(Entry2.get())
    zer = [random.randint(number1, number2)]
    Entry3.delete(0, "end")
    Entry3.insert(0, zer)


buttong = tkinter.Button(text = "Generate", font = ("Arial", 14), command = rger)
buttong.place(x = 100, y = 100)


window.mainloop()