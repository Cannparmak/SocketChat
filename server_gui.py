import socket
import threading
import tkinter as tk
from tkinter import scrolledtext, messagebox
from datetime import datetime

class ChatServerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("TCP Chat Server")
        self.root.geometry("600x650")
        self.root.configure(bg='#2c3e50')
        
        self.server_socket = None
        self.clients = {}  # {addr: socket}
        self.running = False
        
        # Başlık
        title_label = tk.Label(root, text="💬 TCP Chat Server", bg='#2c3e50', 
                              fg='white', font=('Arial', 16, 'bold'))
        title_label.pack(pady=10)
        
        # Server Kontrol Frame
        control_frame = tk.Frame(root, bg='#34495e', padx=10, pady=10)
        control_frame.pack(fill=tk.X, padx=10, pady=5)
        
        tk.Label(control_frame, text="Port:", bg='#34495e', fg='white', 
                font=('Arial', 10)).grid(row=0, column=0, padx=5)
        self.port_entry = tk.Entry(control_frame, width=10, font=('Arial', 10))
        self.port_entry.insert(0, "8080")
        self.port_entry.grid(row=0, column=1, padx=5)
        
        self.start_btn = tk.Button(control_frame, text="Server Başlat", command=self.start_server,
                                   bg='#27ae60', fg='white', font=('Arial', 10, 'bold'), width=12)
        self.start_btn.grid(row=0, column=2, padx=5)
        
        self.stop_btn = tk.Button(control_frame, text="Server Durdur", command=self.stop_server,
                                 bg='#e74c3c', fg='white', font=('Arial', 10, 'bold'), 
                                 width=12, state='disabled')
        self.stop_btn.grid(row=0, column=3, padx=5)
        
        # Durum Label
        self.status_label = tk.Label(root, text="● Server Kapalı", bg='#2c3e50', fg='#e74c3c',
                                    font=('Arial', 11, 'bold'))
        self.status_label.pack(pady=5)
        
        # Bağlı Clientlar
        clients_frame = tk.Frame(root, bg='#2c3e50')
        clients_frame.pack(fill=tk.X, padx=10, pady=5)
        
        tk.Label(clients_frame, text="Bağlı Kullanıcılar:", bg='#2c3e50', fg='white',
                font=('Arial', 10, 'bold')).pack(anchor=tk.W)
        
        self.clients_listbox = tk.Listbox(clients_frame, height=4, bg='#ecf0f1', 
                                         fg='#2c3e50', font=('Arial', 9))
        self.clients_listbox.pack(fill=tk.X, pady=2)
        
        # Log Area
        log_frame = tk.Frame(root, bg='#2c3e50')
        log_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        tk.Label(log_frame, text="Server Log:", bg='#2c3e50', fg='white',
                font=('Arial', 10, 'bold')).pack(anchor=tk.W)
        
        self.log_area = scrolledtext.ScrolledText(log_frame, wrap=tk.WORD, state='disabled',
                                                 bg='#ecf0f1', fg='#2c3e50', 
                                                 font=('Consolas', 9), height=12)
        self.log_area.pack(fill=tk.BOTH, expand=True, pady=2)
        
        # Mesaj Gönderme Frame
        message_frame = tk.Frame(root, bg='#2c3e50')
        message_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Label(message_frame, text="Mesaj Gönder:", bg='#2c3e50', fg='white',
                font=('Arial', 10, 'bold')).pack(anchor=tk.W, pady=(0, 5))
        
        send_frame = tk.Frame(message_frame, bg='#2c3e50')
        send_frame.pack(fill=tk.X)
        
        self.message_entry = tk.Entry(send_frame, font=('Arial', 10), state='disabled')
        self.message_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        self.message_entry.bind('<Return>', lambda e: self.send_message_to_all())
        
        self.send_btn = tk.Button(send_frame, text="Herkese Gönder", command=self.send_message_to_all,
                                 bg='#3498db', fg='white', font=('Arial', 9, 'bold'),
                                 width=15, state='disabled')
        self.send_btn.pack(side=tk.RIGHT)
        
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        
    def log(self, message, color='#2c3e50'):
        self.log_area.config(state='normal')
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.log_area.insert(tk.END, f"[{timestamp}] {message}\n")
        self.log_area.see(tk.END)
        self.log_area.config(state='disabled')
        
    def update_clients_list(self):
        self.clients_listbox.delete(0, tk.END)
        for addr in self.clients.keys():
            self.clients_listbox.insert(tk.END, f"📱 {addr[0]}:{addr[1]}")
            
    def start_server(self):
        try:
            port = int(self.port_entry.get())
            
            self.server_socket = socket.socket()
            self.server_socket.bind(('', port))
            self.server_socket.listen(5)
            self.running = True
            
            self.log(f"✓ Server başlatıldı - Port: {port}")
            self.status_label.config(text=f"● Server Çalışıyor (Port: {port})", fg='#27ae60')
            
            self.start_btn.config(state='disabled')
            self.stop_btn.config(state='normal')
            self.port_entry.config(state='disabled')
            self.message_entry.config(state='normal')
            self.send_btn.config(state='normal')
            
            # Client kabul etme thread'i
            accept_thread = threading.Thread(target=self.accept_clients, daemon=True)
            accept_thread.start()
            
        except Exception as e:
            messagebox.showerror("Hata", f"Server başlatılamadı:\n{e}")
            
    def accept_clients(self):
        while self.running:
            try:
                client_socket, addr = self.server_socket.accept()
                self.clients[addr] = client_socket
                self.log(f"+ Yeni bağlantı: {addr}")
                self.update_clients_list()
                
                # Hoş geldin mesajı
                client_socket.send("Server'a hoş geldiniz! Mesaj göndermek için yazın.".encode())
                
                # Client için thread başlat
                client_thread = threading.Thread(target=self.handle_client, 
                                                args=(client_socket, addr), daemon=True)
                client_thread.start()
                
            except:
                if self.running:
                    break
                    
    def handle_client(self, client_socket, addr):
        try:
            while self.running:
                data = client_socket.recv(1024).decode()
                
                if not data or data.strip().lower() == 'exit':
                    self.log(f"- Client ayrıldı: {addr}")
                    break
                    
                self.log(f"[{addr}] {data}")
                
        except Exception as e:
            self.log(f"! Hata ({addr}): {str(e)[:50]}")
        finally:
            if addr in self.clients:
                del self.clients[addr]
                self.update_clients_list()
            try:
                client_socket.close()
            except:
                pass
                
    def send_message_to_all(self):
        message = self.message_entry.get().strip()
        if not message:
            return
            
        if not self.clients:
            messagebox.showinfo("Bilgi", "Henüz bağlı client yok!")
            return
            
        self.log(f"📢 Toplu mesaj: {message}")
        
        disconnected = []
        for addr, client_socket in self.clients.items():
            try:
                client_socket.send(message.encode())
            except:
                disconnected.append(addr)
                
        # Bağlantısı kopan clientları temizle
        for addr in disconnected:
            del self.clients[addr]
            self.log(f"- Bağlantı koptu: {addr}")
            
        self.update_clients_list()
        self.message_entry.delete(0, tk.END)
        
    def stop_server(self):
        self.running = False
        
        # Tüm clientları kapat
        for addr, client_socket in list(self.clients.items()):
            try:
                client_socket.send("Server kapatılıyor...".encode())
                client_socket.close()
            except:
                pass
                
        self.clients.clear()
        self.update_clients_list()
        
        if self.server_socket:
            try:
                self.server_socket.close()
            except:
                pass
                
        self.log("✗ Server durduruldu")
        self.status_label.config(text="● Server Kapalı", fg='#e74c3c')
        
        self.start_btn.config(state='normal')
        self.stop_btn.config(state='disabled')
        self.port_entry.config(state='normal')
        self.message_entry.config(state='disabled')
        self.send_btn.config(state='disabled')
        
    def on_closing(self):
        if self.running:
            self.stop_server()
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = ChatServerGUI(root)
    root.mainloop()
