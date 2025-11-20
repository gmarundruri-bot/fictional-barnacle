from tkinter import *  

class App: 
    def __init__(self, root):
        self.root = root
        root.title("App")
        root.geometry("300x200")  

root = Tk()
my_gui = App(root)  
root.mainloop()