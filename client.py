import socket
import threading

# Socket oluştur
s = socket.socket()
print("Socket oluşturuldu.")

port = 8080

# Server'a bağlan
try:
    s.connect(('127.0.0.1', port))
    print("Server'a bağlanıldı!")
except Exception as e:
    print(f"Bağlantı hatası: {e}")
    exit()

# Server'dan hoş geldin mesajını al
welcome_msg = s.recv(1024).decode()
print(f"\n[Server]: {welcome_msg}\n")

def receive_messages():
    """Server'dan gelen mesajları dinleyen thread"""
    while True:
        try:
            data = s.recv(1024).decode()
            if not data:
                print("\n[!] Server bağlantıyı kapattı.")
                break
            if data.strip().lower() == 'exit':
                print("\n[!] Server bağlantıyı sonlandırdı.")
                break
            print(f"\n[Server]: {data}")
            print("Siz: ", end="", flush=True)
        except:
            print("\n[!] Bağlantı koptu.")
            break

# Mesaj alma thread'ini başlat
receive_thread = threading.Thread(target=receive_messages)
receive_thread.daemon = True
receive_thread.start()

# Mesaj gönderme döngüsü
try:
    while True:
        message = input("Siz: ")
        s.send(message.encode())
        
        if message.strip().lower() == 'exit':
            print("[!] Bağlantı kapatılıyor...")
            break
            
except KeyboardInterrupt:
    print("\n[!] Bağlantı sonlandırılıyor...")
except Exception as e:
    print(f"\n[!] Hata: {e}")
finally:
    s.close()
    print("[!] Bağlantı kapatıldı.")


