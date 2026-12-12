from tkinter import *
from tkinter.ttk import *
import random
screen = Tk()
screen.geometry('500x250')
lable = Label(screen, text='Coding Class Registration', font='georgia 40')
selection = random.randint(0, 0)
lable.pack(side='top')
label = Label(screen, text='Course Selection') 
label.place(x=190, y=50)
listt = ['Cybersecurity Course', 'Programming Course', 'Website Course']
text = StringVar()
ComboBox = Combobox(screen, textvariable=text)
ComboBox['values'] = listt
ComboBox.place(x=150, y=75)
entry = Entry(screen)
'''entry.place(x=150, y=75)
def bruh():
    global course
    if entry.get() == 'Programming Course' and selection != 1:
        course = True
        entry.delete(0, END)
        entry.insert(0, 'Course Selected! Now go and touch grass🌿')
    elif entry.get() == 'Website Course' and selection != 2:
        course = True
        entry.delete(0, END)
        entry.insert(0, 'Course Selected! Now go and touch grass🌿')
    elif entry.get() == 'Cybersecurity Course' and selection != 3:
        course = True
        entry.delete(0, END)
        entry.insert(0, 'Course Selected! Now go and touch grass🌿')
    else:
        course = False
        entry.delete(0, END)
        entry.insert(0, 'Course Not Selected: Pick One Of The Following: Cybersecurity Course, Website Course Or Programming Course')
button = Button(screen, command=bruh,  text='             Pick Course           ')
button.place(x=150, y=100)'''
text2 = StringVar()
morning = random.randint(4, 11)
evening = random.randint(1, 8)
radiobutton1 = Radiobutton(screen, text='Morning {}AM'.format(morning), value=('Morning ' + str(morning) + 'AM'), variable=text2)
radiobutton2 = Radiobutton(screen, text='Evening {}PM'.format(evening), value=('Evening ' + str(evening) + 'PM'), variable=text2)
radiobutton1.place(x=395, y=100)
radiobutton2.place(x=395, y=125)
def clear():
    button2 = Button(screen, text='                                                                           \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n You Have Completed the admition form. Go Touch Grass. \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n                                                                           ')
    button2.place(x=50, y=0)
button = Button(screen, text=' Register Form ', command=clear)
button.place(x=188, y=100)
screen.mainloop()