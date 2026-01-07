from tkinter import *

window = Tk()
window.title("Calculator")
window.geometry("400x300")

EntryInput = Entry(window,width = 50, borderwidth = 5)
EntryInput.grid(row = 1, column = 1)

def click(number):
    text = EntryInput.get()
    EntryInput.delete(0, END)
    EntryInput.insert(0, text+str(number))

x = 10
y = 60
button1 = Button(window, text = "1", width=8, command = lambda: click(1), )
button1.place(x=x, y=y)

x += 90
button2 = Button(window, text = "2", width=8, command = lambda: click(2), )
button2.place(x=x, y=y)

x += 90
button3 = Button(window, text = "3", width=8, command = lambda: click(3), )
button3.place(x=x, y=y)

x = 10
y = 100
button1 = Button(window, text = "4", width=8, command = lambda: click(4), )
button1.place(x=x, y=y)

x += 90
button2 = Button(window, text = "5", width=8, command = lambda: click(5), )
button2.place(x=x, y=y)

x += 90
button3 = Button(window, text = "6", width=8, command = lambda: click(6), )
button3.place(x=x, y=y)

x = 10
y = 140
button1 = Button(window, text = "7", width=8, command = lambda: click(7), )
button1.place(x=x, y=y)

x += 90
button2 = Button(window, text = "8", width=8, command = lambda: click(8), )
button2.place(x=x, y=y)

x += 90
button3 = Button(window, text = "9", width=8, command = lambda: click(9), )
button3.place(x=x, y=y)

x = 100
y = 180
button1 = Button(window, text = "0", width=8, command = lambda: click(0), )
button1.place(x=x, y=y)
operator = "Addition"
number1=0
def Addition():
    global operator
    strnumber = EntryInput.get()
    operator = "Addition"
    global number1
    number1 = int(strnumber)
    EntryInput.delete(0, END)

def Subtraction():
    global operator
    global number1
    strnumber = EntryInput.get()
    operator = "Subtraction"
    number1 = int(strnumber)
    EntryInput.delete(0, END)

def Multiplication():
    global operator
    global number1
    strnumber = EntryInput.get()
    operator = "Multiplication"
    number1 = int(strnumber)
    EntryInput.delete(0, END)

def Division():
    global operator
    global number1
    strnumber = EntryInput.get()
    operator = "Division"
    number1 = int(strnumber)
    EntryInput.delete(0, END)

def  Equal():
    global operator
    global number1
    strnumber = EntryInput.get()
    number2 = int(strnumber)
    EntryInput.delete(0, END)
    if operator == "Addition":
        answer = number1 + number2
    elif operator == "Subtraction":
        answer = number1 - number2
    elif operator == "Multiplication":
        answer = number1 * number2
    elif operator == "Division":
        answer = number1 // number2
    EntryInput.insert(0, answer)
    number1 = 0
    number2 = 0

def Clear():
    EntryInput.delete(0, END)
    EntryInput.insert(0, "")
x = 270
y = 60
button1 = Button(window, text = "+", width=8, command = lambda: Addition(), )
button1.place(x=x, y=y)

x = 270
y += 40
button1 = Button(window, text = "-", width=8, command = lambda: Subtraction(), )
button1.place(x=x, y=y)

x = 270
y += 40
button1 = Button(window, text = "*", width=8, command = lambda: Multiplication(), )
button1.place(x=x, y=y)

x = 270
y += 40
button1 = Button(window, text = "/", width=8, command = lambda: Division(), )
button1.place(x=x, y=y)

x = 190
button1 = Button(window, text = "=", width=8, command = lambda: Equal(), )
button1.place(x=x, y=y)

x = 10
button1 = Button(window, text = "clear", width=8, command = lambda: Clear(), )
button1.place(x=x, y=y)

window.mainloop()

