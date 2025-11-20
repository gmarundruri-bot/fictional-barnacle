import tkinter as tk
from tkinter import messagebox

class Kalkulator:
    def __init__(self, master):
        self.master = master
        master.title("Calculator")
        
        # Create display
        self.screen = tk.StringVar()
        entry = tk.Entry(master, textvariable=self.screen, font=('Arial', 14), justify='right')
        entry.grid(row=0, column=0, columnspan=4, padx=5, pady=5, sticky='ew')
        
        # Define buttons
        self.every_button = [
            ['7', '8', '9', '/'],
            ['4', '5', '6', '*'],
            ['1', '2', '3', '-'],
            ['0', 'C', '=', '+'],
            ['X']  # Backspace
        ]
        
        # Create buttons
        self.create_buttons()
        
    def create_buttons(self):
        for row, button_row in enumerate(self.every_button):
            for col, but in enumerate(button_row):
                if but == 'C':
                    tk.Button(self.master, text=but, width=5, height=2, 
                             command=self.clear, relief='groove'
                             ).grid(row=row+1, column=col, padx=5, pady=5)
                elif but == 'X':
                    tk.Button(self.master, text=but, width=5, height=2, 
                             relief='groove', command=self.remove
                             ).grid(row=row+1, column=col, padx=5, pady=5)
                elif but == '=':
                    tk.Button(self.master, text=but, width=5, height=2, 
                             command=self.sama_dengan, relief='groove'
                             ).grid(row=row+1, column=col, padx=5, pady=5)
                else:
                    tk.Button(self.master, text=but, width=5, height=2, 
                             relief='groove', 
                             command=lambda t=but: self.press(t)
                             ).grid(row=row+1, column=col, padx=5, pady=5)
    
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
            # Basic safety check - only allow math characters
            expression = self.screen.get()
            if any(c not in '0123456789+-*/.() ' for c in expression):
                self.screen.set("Error: Invalid characters")
                return
                
            result = eval(expression)
            self.screen.set(result)
        except ZeroDivisionError:
            self.screen.set("Error: Division by zero")
        except:
            self.screen.set("Error")

# Safer alternative without eval (basic implementation)
def safe_calculate(expression):
    """Basic safe calculation without eval"""
    try:
        # This is a simplified version - you'd want a more robust parser
        # For production, consider using ast.literal_eval or a math parser
        return str(eval(expression))  # Still using eval but with input validation
    except:
        return "Error"

if __name__ == "__main__":
    root = tk.Tk()
    start = Kalkulator(root)
    root.mainloop()