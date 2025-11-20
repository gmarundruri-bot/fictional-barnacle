import tkinter as tk
from tkinter import scrolledtext
import random
import datetime

class SimpleChatbotGUI:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Chatbot Sederhana")
        self.window.geometry("500x600")
        self.window.configure(bg='#00cfb4')
        
        # Database respons chatbot
        self.responses = {
            'sapaan': [
                "Halo! Senang bertemu denganmu!",
                "Hai! Ada yang bisa saya bantu?",
                "Halo! Bagaimana kabarmu hari ini?"
            ],
            'perkenalan': [
                "Saya adalah chatbot sederhana yang dibuat dengan Python",
                "Namaku ChatBot, senang berkenalan denganmu!",
                "Aku chatbot yang siap membantumu"
            ],
            'kabar': [
                "Saya baik-baik saja, terima kasih!",
                "Luar biasa! Bagaimana denganmu?",
                "Sangat baik! Senang kamu bertanya"
            ],
            'waktu': [
                "Sekarang jam: {}",
                "Waktu saat ini: {}",
                "Jam menunjukkan: {}"
            ],
            'tanggal': [
                "Hari ini: {}",
                "Tanggal hari ini: {}",
                "Sekarang tanggal: {}"
            ],
            'terima_kasih': [
                "Sama-sama! Senang bisa membantu",
                "Dengan senang hati!",
                "Terima kasih kembali!"
            ],
            'default': [
                "Maaf, saya belum paham maksudmu",
                "Bisa kamu jelaskan dengan cara lain?",
                "Saya masih belajar, bisa ulangi?",
                "Menarik! Ceritakan lebih banyak"
            ]
        }
        
        self.setup_gui()
    
    def setup_gui(self):
        # Header
        header_frame = tk.Frame(self.window, bg='#4CAF50', height=80)
        header_frame.pack(fill=tk.X, padx=10, pady=10)
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(
            header_frame, 
            text="🤖 Chatbot Sederhana", 
            font=('Arial', 16, 'bold'), 
            bg='#4CAF50', 
            fg='white'
        )
        title_label.pack(expand=True)
        
        # Area chat history
        chat_frame = tk.Frame(self.window, bg='white')
        chat_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        self.chat_history = scrolledtext.ScrolledText(
            chat_frame,
            wrap=tk.WORD,
            width=60,
            height=20,
            font=('Arial', 10),
            bg='#ffffff',
            fg='#333333'
        )
        self.chat_history.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        self.chat_history.config(state=tk.DISABLED)
        
        # Input frame
        input_frame = tk.Frame(self.window, bg='#f0f0f0')
        input_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.user_input = tk.Entry(
            input_frame,
            font=('Arial', 12),
            width=40,
            bg='white',
            relief=tk.FLAT
        )
        self.user_input.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        self.user_input.bind('<Return>', lambda event: self.send_message())
        
        send_button = tk.Button(
            input_frame,
            text="Kirim",
            font=('Arial', 10, 'bold'),
            bg='#4CAF50',
            fg='white',
            relief=tk.FLAT,
            command=self.send_message
        )
        send_button.pack(side=tk.RIGHT)
        
        # Tambahkan pesan welcome
        self.add_message("ChatBot", "Ubur-ubur ikan lele, pesananmu sudah diterima le!!!")
    
    def get_bot_response(self, user_message):
        user_message = user_message.lower()
        
        # Cek kata kunci dalam pesan user
        if any(word in user_message for word in ['halo', 'hai', 'hi', 'hello']):
            return random.choice(self.responses['sapaan'])
        
        elif any(word in user_message for word in ['siapa', 'nama', 'kenalan']):
            return random.choice(self.responses['perkenalan'])
        
        elif any(word in user_message for word in ['apa kabar', 'how are you', 'kabarmu']):
            return random.choice(self.responses['kabar'])
        
        elif any(word in user_message for word in ['jam', 'waktu', 'pukul']):
            current_time = datetime.datetime.now().strftime("%H:%M:%S")
            return random.choice(self.responses['waktu']).format(current_time)
        
        elif any(word in user_message for word in ['tanggal', 'hari ini', 'hari apa']):
            current_date = datetime.datetime.now().strftime("%A, %d %B %Y")
            return random.choice(self.responses['tanggal']).format(current_date)
        
        elif any(word in user_message for word in ['terima kasih', 'thanks', 'makasih']):
            return random.choice(self.responses['terima_kasih'])
        
        elif any(word in user_message for word in ['bye', 'selamat tinggal', 'sampai jumpa']):
            return "Sampai jumpa! Senang bisa mengobrol denganmu 💫"
        
        else:
            return random.choice(self.responses['default'])
    
    def send_message(self):
        user_message = self.user_input.get().strip()
        
        if user_message:
            # Tampilkan pesan user
            self.add_message("Anda", user_message)
            self.user_input.delete(0, tk.END)
            
            # Beri jeda sebelum bot merespons (seperti berpikir)
            self.window.after(1000, self.bot_response, user_message)
    
    def bot_response(self, user_message):
        response = self.get_bot_response(user_message)
        self.add_message("ChatBot", response)
    
    def add_message(self, sender, message):
        self.chat_history.config(state=tk.NORMAL)
        
        # Format pesan berdasarkan pengirim
        if sender == "Anda":
            self.chat_history.insert(tk.END, f"Anda: ", 'user')
            self.chat_history.insert(tk.END, f"{message}\n", 'user_message')
        else:
            self.chat_history.insert(tk.END, f"ChatBot: ", 'bot')
            self.chat_history.insert(tk.END, f"{message}\n", 'bot_message')
        
        self.chat_history.config(state=tk.DISABLED)
        self.chat_history.see(tk.END)
    
    def run(self):
        # Konfigurasi style untuk teks
        self.chat_history.tag_config('user', foreground='#2196F3', font=('Arial', 10, 'bold'))
        self.chat_history.tag_config('user_message', foreground='#2196F3')
        self.chat_history.tag_config('bot', foreground='#4CAF50', font=('Arial', 10, 'bold'))
        self.chat_history.tag_config('bot_message', foreground='#4CAF50')
        
        self.window.mainloop()

# Jalankan chatbot
if __name__ == "__main__":
    chatbot = SimpleChatbotGUI()
    chatbot.run()