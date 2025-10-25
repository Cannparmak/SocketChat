#TCP soket kütüphanesi import ediyoruz
import socket
import sys
import threading

#socket değişkeni yaratılıyor
s = socket.socket()
print("Socket succesfully created.")

#dinlenecek port numarası 8080 olarak belirliyoruz.
port = 8080

#soketi yerel IP ve Porta bağla. '' parametresi tüm ağ arayüzlerini temsil eder (0.0.0.0)
s.bind(('',port))
print ("Socket binded to %s" %(port)) 

#dinleme modu
s.listen(5) #buradaki 5 backlog yani bağlantı kuyruğunun maksimum uzunluğu
print("Socket is listening on port", port)

def handle_client(c, addr):
    """Her client için ayrı thread'de çalışacak fonksiyon"""
    print(f"\n[+] {addr} bağlandı!")
    
    # Hoş geldin mesajı gönder
    c.send("Servera hoş geldiniz! Mesaj göndermek için yazın, çıkmak için 'exit' yazın.".encode())
    
    try:
        while True:
            # Client'tan mesaj al
            data = c.recv(1024).decode()
            
            if not data or data.strip().lower() == 'exit':
                print(f"[-] {addr} bağlantıyı kapattı.")
                break
                
            print(f"[{addr}] Client: {data}")
            
            # Server'dan cevap gönder
            response = input(f"[Server -> {addr}] Mesajınız: ")
            c.send(response.encode())
            
            if response.strip().lower() == 'exit':
                print(f"[-] {addr} ile bağlantı sonlandırıldı.")
                break
                
    except Exception as e:
        print(f"[!] Hata oluştu ({addr}): {e}")
    finally:
        c.close()
        print(f"[-] {addr} bağlantısı kapatıldı.")

try:
    while True:
        # Yeni bağlantı kabul et
        c, addr = s.accept()
        
        # Her client için yeni thread başlat
        client_thread = threading.Thread(target=handle_client, args=(c, addr))
        client_thread.start()
        
except KeyboardInterrupt:
    print("\n[!] Server interrupted, shutting down.")
finally:
    s.close()
    print("[!] Server kapatıldı.")

    