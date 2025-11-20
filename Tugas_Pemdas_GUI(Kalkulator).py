from tkinter import *

class Kalkulator:
    def __init__(self, master):
        self.master = master
        master.title("Kalkulator Sederhana")
        master.geometry("250x300")

        self.screen = StringVar()
        self.screen_entry = Entry(master, textvariable=self.screen, width=25, font=('Arial', 11))
        self.screen_entry.grid(row=0, column=0, columnspan=25, padx=10, pady=10)

        self.every_button = [
            ('C', 1, 0), ('X', 1, 1), ('%', 1, 2), ('+', 1, 3),
            ('1', 2, 0), ('2', 2, 1), ('3', 2, 2), ('-', 2, 3),
            ('4', 3, 0), ('5', 3, 1), ('6', 3, 2), ('/', 3, 3),
            ('7', 4, 0), ('8', 4, 1), ('9', 4, 2), ('*', 4, 3),
            (',', 5, 0), ('0', 5, 1), ('.', 5, 2), ('=', 5, 3)
        ]

        for but, rows, col in self.every_button:
            if but == 'C':
                Button(master, text=but, width=5, height=2, command=self.clear, relief='groove').grid(row=rows, column=col, padx=5, pady=5)

            elif but =='X':
                Button(master, text=but, width=5, height=2, relief='groove', command=self.remove).grid(row=rows, column=col, padx=5, pady=5)

            elif but == '=':
                Button(master, text=but, width=5, height=2, command=self.sama_dengan, relief='groove').grid(row=rows, column=col, padx=5, pady=5)

            else:
                Button(master, text=but, width=5, height=2, relief='groove', command=lambda t=but:self.press(t)).grid(row=rows, column=col, padx=5, pady=5)

    def press(self, values):
        current = self.screen.get() + values
        self.screen.set(current)

    def remove(self):
        now = self.screen.get()
        hapus = now[:-1]
        self.screen.set(hapus)

    def clear(self):
        self.screen.set("")
    
    def sama_dengan(self):
        try:
            result = eval(self.screen.get())
            self.screen.set(result)

        except:
            self.screen.set("Error")

root = Tk()
start = Kalkulator(root)
root.mainloop()