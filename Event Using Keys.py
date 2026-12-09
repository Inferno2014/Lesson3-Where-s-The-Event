from tkinter import *
import random
ran_num = random.randint(1,9)
root = Tk()
root.title('Event Handler')
root.geometry('500x400')
label = Label(text='Event Handling',bg='lightblue')
label.pack()
def event_handle(event):
    t = event.char
    if int(t) == ran_num:
        print('You guessed the number ' + str(ran_num),'correctly!')
    elif int(t) != ran_num:
        print("It's okay! Keep trying!")
root.bind('<Key>',event_handle)
root.mainloop()