from tkinter import *
root = Tk()
root.title('Event Handler')
root.geometry('500x400')
label = Label(text='Event Handling',bg='lightblue')
label.pack()
def event_handle(e):
    print('Button Was Clicked')
btn = Button(root,text='Click Me',bg='yellow')
btn.pack()
btn.bind('<Button - 1>',event_handle)
root.mainloop()