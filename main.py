from tkinter import *

window = Tk()
window.title("Getting Started with Widgets")
window.geometry("400x300")

def calculate_product():
    num1 = int(entry1.get())
    num2 = int(entry2.get())
    product = num1 * num2
    result_box.delete("1.0", END)
    result_box.insert(END, product)

title_label = Label(window, text="This app calculates the product of two numbers")
title_label.pack(pady=10)

label1 = Label(window, text="Enter first number:")
label1.pack()

entry1 = Entry(window)
entry1.pack()

label2 = Label(window, text="Enter second number:")
label2.pack()

entry2 = Entry(window)
entry2.pack()

button = Button(window, text="Calculate Product", command=calculate_product)
button.pack(pady=10)

result_box = Text(window, height=2, width=25)
result_box.pack()

window.mainloop()