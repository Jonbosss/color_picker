from tkinter import *
from tkinter import colorchooser

root = Tk()
root.title('Color_Picker')
root.geometry('400x400')


def color_picker():
    my_color = colorchooser.askcolor()[1]
    my_label = Label(root, text=my_color).pack(pady=10)
    my_label2 = Label(root, text="You Picked a Color!",
                      font=('Helvetica', 32), bg=my_color).pack()


myButton = Button(root, text="Choose a Color!", command=color_picker)
myButton.pack()


root.mainloop()
