def simple_chatbot():
    print("Chatbot: Halo! Saya chatbot sederhana. Ketik 'bye' untuk keluar")
    
    while True:
        user_input = input("You: ").lower()
        
        if user_input == 'bye' or user_input == 'exit':
            print("Chatbot: Sampai jumpa! Semoga harimu menyenangkan!")
            break
        elif 'halo' in user_input or 'hai' in user_input:
            print("Chatbot: Halo! Apa kabar?")
        elif 'baik' in user_input:
            print("Chatbot: Senang mendengarnya! Ada yang bisa saya bantu?")
        elif 'nama' in user_input:
            print("Chatbot: Saya adalah chatbot Python. Siapa namamu?")
        elif 'terima kasih' in user_input:
            print("Chatbot: Sama-sama! Senang bisa membantu")
        elif 'apa kabar' in user_input:
            print("Chatbot: Saya baik-baik saja, terima kasih!")
        else:
            print("Chatbot: Maaf, saya belum paham maksudmu. Bisa coba tanya hal lain?")

# Jalankan chatbot
simple_chatbot()