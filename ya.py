from tkinter import *

class MyFirstGUI:
    def __init__(self, master):
        self.master = master
        menubar = Menu(master)
        master['menu'] = menubar
        
        # Menu 1
        block_menu = Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Menu 1", menu=block_menu)
        block_menu.add_command(label="Command 1.1", command=self.show_halo)
        
        # Menu 2
        block_menu2 = Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Menu 2", menu=block_menu2)
        block_menu2.add_command(label="Command 2.1", command=self.show_input)
        
        # Label untuk menampilkan pesan
        self.label = Label(master, text="")
        self.label.pack(pady=10)
        
        # Entry untuk nama dan kelas (awalnya tidak ditampilkan)
        self.entry_nama = Entry(master)
        self.entry_kelas = Entry(master)
        self.submit_button = Button(master, text="Submit", command=self.submit_data)

    def show_halo(self):
        import ya

    def show_input(self):
        # Selalu tampilkan input dan tombol submit
        self.entry_nama.pack(pady=5)
        self.entry_kelas.pack(pady=5)
        self.submit_button.pack(pady=5)
        # Ubah label
        self.label.config(text="Masukkan Nama dan Kelas:")

    def submit_data(self):
        nama = self.entry_nama.get()
        kelas = self.entry_kelas.get()
        if nama and kelas:
            self.label.config(text=f"Nama: {nama}, Kelas: {kelas}")
        else:
            self.label.config(text="Harap isi nama dan kelas!")

root = Tk()
my_gui = MyFirstGUI(root)
root.mainloop()
