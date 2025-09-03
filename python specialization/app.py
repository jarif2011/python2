from tkinter import *

from tkinter.ttk import *

import tkinter.font as f

window=Tk()

window.geometry("500x500")

window.title("Temperature Converter")

def conversion():

    celcius= int(celciusbox.get())

    farenheit= ((celcius) * 9/5) + 32

    answer.config(text="Temperture in Farenheit is " + str(farenheit))

heading=Label (window, text="Celcius to Farenheit Convertor ", font=f.Font(size=30))

heading.place(x=100,y=30)

label1= Label(window,text="Enter the temperature in celcius ")

label1.place(x=150, y=75)

celciusbox= Entry(window, width=20)

celciusbox.place(x=150, y=120)

answer=Label(window)

answer.place(x=150,y=300)

convert=Button(window, text="Convert", command=conversion)

convert.place(x=150,y=350)

window.mainloop()

