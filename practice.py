from tkinter import *


'''
root = Tk()
root.title("Relif example")
root.geometry("500x200")


button = Button(root,text='Flat',relief='flat')
button.pack()

button2 = Button(root,text='Raised',relief='raised')
button2.pack()

button3 = Button(root,text='Sunken',relief='sunken')
button3.pack()

button4 = Button(root,text='Groove',relief='groove')
button4.pack()

button3 = Button(root,text='Ridge',relief='ridge')
button3.pack()
'''
root = Tk()
root.title("Command examples")
root.geometry("500x200")
'''
button1 = Button(root,text='Arrow',cursor='arrow')
button1.pack()

button2 = Button(root,text='Circle',cursor='circle')
button2.pack()

button3 = Button(root,text='Clock',cursor='clock')
button3.pack()

button4 = Button(root,text='Cross',cursor='cross')
button4.pack()

button5 = Button(root,text='Hand',cursor='hand')
button5.pack()

button6 = Button(root,text='Heart',cursor='heart')
button6.pack()

def sya_hello():
    print("Hello User!")
    
b1 = Button(root, text="Press here", command=sya_hello)
b1.pack()
'''

b2 = Button(root, 
            text="Hello", 
            bg = 'yellow',
            fg = 'red',
            width = 20,
            height = 3,
            relief='raised',
            anchor='e')
b2.pack()

root.mainloop()