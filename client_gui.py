import socket
import threading
import tkinter as tk
from tkinter import scrolledtext, messagebox
from datetime import datetime

class ChatClientGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("TCP Chat Client")
        self.root.geometry("500x600")
        self.root.configure(bg='#2c3e50')
        
        self.socket = None
        self.connected = False
        
        # Bağlantı Frame
        connection_frame = tk.Frame(root, bg='#34495e', padx=10, pady=10)
        connection_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Label(connection_frame, text="Server IP:", bg='#34495e', fg='white', font=('Arial', 10)).grid(row=0, column=0, padx=5)
        self.ip_entry = tk.Entry(connection_frame, width=15, font=('Arial', 10))
        self.ip_entry.insert(0, "127.0.0.1")
        self.ip_entry.grid(row=0, column=1, padx=5)
        
        tk.Label(connection_frame, text="Port:", bg='#34495e', fg='white', font=('Arial', 10)).grid(row=0, column=2, padx=5)
        self.port_entry = tk.Entry(connection_frame, width=10, font=('Arial', 10))
        self.port_entry.insert(0, "8080")
        self.port_entry.grid(row=0, column=3, padx=5)
        
        self.connect_btn = tk.Button(connection_frame, text="Bağlan", command=self.connect_to_server, 
                                     bg='#27ae60', fg='white', font=('Arial', 10, 'bold'), width=10)
        self.connect_btn.grid(row=0, column=4, padx=5)
        
        # Durum Label
        self.status_label = tk.Label(root, text="● Bağlantı Yok", bg='#2c3e50', fg='#e74c3c', 
                                     font=('Arial', 10, 'bold'))
        self.status_label.pack(pady=5)
        
        # Chat Area
        chat_frame = tk.Frame(root, bg='#2c3e50')
        chat_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        tk.Label(chat_frame, text="Sohbet:", bg='#2c3e50', fg='white', 
                font=('Arial', 11, 'bold')).pack(anchor=tk.W)
        
        self.chat_area = scrolledtext.ScrolledText(chat_frame, wrap=tk.WORD, state='disabled',
                                                   bg='#ecf0f1', fg='#2c3e50', font=('Arial', 10),
                                                   height=20)
        self.chat_area.pack(fill=tk.BOTH, expand=True, pady=5)
        
        # Mesaj gönderme Frame
        message_frame = tk.Frame(root, bg='#2c3e50')
        message_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.message_entry = tk.Entry(message_frame, font=('Arial', 11), state='disabled')
        self.message_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        self.message_entry.bind('<Return>', lambda e: self.send_message())
        
        self.send_btn = tk.Button(message_frame, text="Gönder", command=self.send_message,
                                 bg='#3498db', fg='white', font=('Arial', 10, 'bold'), 
                                 width=10, state='disabled')
        self.send_btn.pack(side=tk.RIGHT)
        
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        
    def connect_to_server(self):
        if self.connected:
            messagebox.showwarning("Uyarı", "Zaten bağlısınız!")
            return
            
        try:
            ip = self.ip_entry.get()
            port = int(self.port_entry.get())
            
            self.socket = socket.socket()
            self.socket.connect((ip, port))
            self.connected = True
            
            self.status_label.config(text="● Bağlandı", fg='#27ae60')
            self.connect_btn.config(state='disabled')
            self.message_entry.config(state='normal')
            self.send_btn.config(state='normal')
            self.ip_entry.config(state='disabled')
            self.port_entry.config(state='disabled')
            
            # Hoş geldin mesajını al
            welcome_msg = self.socket.recv(1024).decode()
            self.display_message("Server", welcome_msg, '#16a085')
            
            # Mesaj alma thread'ini başlat
            receive_thread = threading.Thread(target=self.receive_messages, daemon=True)
            receive_thread.start()
            
        except Exception as e:
            messagebox.showerror("Bağlantı Hatası", f"Server'a bağlanılamadı:\n{e}")
            self.connected = False
            
    def receive_messages(self):
        while self.connected:
            try:
                data = self.socket.recv(1024).decode()
                if not data:
                    self.display_message("Sistem", "Server bağlantıyı kapattı.", '#e74c3c')
                    self.disconnect()
                    break
                if data.strip().lower() == 'exit':
                    self.display_message("Sistem", "Server bağlantıyı sonlandırdı.", '#e74c3c')
                    self.disconnect()
                    break
                self.display_message("Server", data, '#16a085')
            except:
                if self.connected:
                    self.display_message("Sistem", "Bağlantı koptu!", '#e74c3c')
                    self.disconnect()
                break
                
    def send_message(self):
        if not self.connected:
            return
            
        message = self.message_entry.get().strip()
        if not message:
            return
            
        try:
            self.socket.send(message.encode())
            self.display_message("Siz", message, '#2980b9')
            self.message_entry.delete(0, tk.END)
            
            if message.lower() == 'exit':
                self.disconnect()
        except Exception as e:
            messagebox.showerror("Hata", f"Mesaj gönderilemedi:\n{e}")
            self.disconnect()
            
    def display_message(self, sender, message, color):
        self.chat_area.config(state='normal')
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        self.chat_area.insert(tk.END, f"[{timestamp}] ", 'timestamp')
        self.chat_area.insert(tk.END, f"{sender}: ", 'sender')
        self.chat_area.insert(tk.END, f"{message}\n", 'message')
        
        self.chat_area.tag_config('timestamp', foreground='#7f8c8d', font=('Arial', 9))
        self.chat_area.tag_config('sender', foreground=color, font=('Arial', 10, 'bold'))
        self.chat_area.tag_config('message', foreground='#2c3e50', font=('Arial', 10))
        
        self.chat_area.see(tk.END)
        self.chat_area.config(state='disabled')
        
    def disconnect(self):
        self.connected = False
        if self.socket:
            try:
                self.socket.close()
            except:
                pass
        
        self.status_label.config(text="● Bağlantı Kesildi", fg='#e74c3c')
        self.message_entry.config(state='disabled')
        self.send_btn.config(state='disabled')
        self.connect_btn.config(state='normal')
        self.ip_entry.config(state='normal')
        self.port_entry.config(state='normal')
        
    def on_closing(self):
        if self.connected:
            try:
                self.socket.send('exit'.encode())
            except:
                pass
            self.disconnect()
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = ChatClientGUI(root)
    root.mainloop()
