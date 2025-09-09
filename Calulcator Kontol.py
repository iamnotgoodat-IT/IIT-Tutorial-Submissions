# Kalkulator Kontol

from tkinter import * # Imports the library we need to get things done

# Starting the window
window = Tk()

window.title("My First Calculator")

# Adding The Labels
myFirstLabel = Label (window, text = "First \nNumber: ")
myFirstLabel.grid(row=0,column=0)

mySecondLabel = Label (window, text = "Second \nNumber: ")
mySecondLabel.grid(row=0,column=2)

# Adding Entry

FirstNumber = StringVar()
FirstEntry = Entry(window, width = 5, textvariable = FirstNumber)
FirstEntry.grid(row=1,column=0)

SecondNumber = StringVar()
SecondEntry = Entry(window, width = 5, textvariable = SecondNumber)
SecondEntry.grid(row=1,column=2)

ThirdNumber = StringVar()
ThirdEntry = Entry(window, state= "readonly", width = 5, textvariable = ThirdNumber)
ThirdEntry.grid(row=4,column=0, columnspan =3, padx= 40, pady =5)

# Button Functions
def add(): # Addition
    num1 = eval(FirstNumber.get())
    num2 = eval (SecondNumber.get())
    sum = num1 + num2
    ThirdNumber.set(str(sum))

def subtract(): # Subtraction
    num1 = eval(FirstNumber.get())
    num2 = eval(SecondNumber.get())
    sum = num1 - num2
    ThirdNumber.set(str(sum))

def multiply(): # Multiplication
    num1 = eval(FirstNumber.get())
    num2 = eval(SecondNumber.get())
    sum = num1 * num2
    ThirdNumber.set(str(sum))

def divide():  # Division
    num1 = eval(FirstNumber.get())
    num2 = eval(SecondNumber.get())
    sum = num1 / num2
    ThirdNumber.set(str(sum))
    
# Adding Buttons
btnAdd = Button(window, text='+', width=3, command=add)
btnAdd.grid(row =0, column =1, padx = 15)

btnMinus = Button(window, text='-', width=3, command=subtract)
btnMinus.grid(row =1, column =1, padx = 15)

btnTimes = Button(window, text='×', width=3, command=multiply)
btnTimes.grid(row =2, column =1, padx = 15)

btnDivide = Button(window, text='÷', width=3, command=divide)
btnDivide.grid(row =3, column =1, padx = 15)


    


