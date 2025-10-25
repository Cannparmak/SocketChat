# 💬 TCP Socket Mesajlaşma Programı

Python ile geliştirilmiş TCP socket tabanlı mesajlaşma uygulaması. Hem konsol hem de GUI (Tkinter) arayüzleri mevcut.

## 📁 Dosyalar

### Konsol Versiyonları:
- `server.py` - Konsol tabanlı server
- `client.py` - Konsol tabanlı client

### GUI Versiyonları:
- `server_gui.py` - Grafiksel arayüzlü server 🖥️
- `client_gui.py` - Grafiksel arayüzlü client 💻

## 🚀 Kullanım

### GUI Versiyonu (Önerilen):

#### 1. Server'ı Başlatın:
```powershell
python server_gui.py
```
- Port numarasını girin (varsayılan: 8080)
- "Server Başlat" butonuna tıklayın
- Server çalışmaya başlayacak ve bağlantıları dinleyecek

#### 2. Client'ı Başlatın:
```powershell
python client_gui.py
```
- Server IP'sini girin (yerel: 127.0.0.1)
- Port numarasını girin (8080)
- "Bağlan" butonuna tıklayın
- Mesajlaşmaya başlayın!

### Konsol Versiyonu:

#### 1. Server:
```powershell
python server.py
```

#### 2. Client (ayrı terminal):
```powershell
python client.py
```

## ✨ Özellikler

### GUI Versiyonu:
- 🎨 Modern ve kullanıcı dostu arayüz
- 🔌 Kolay bağlantı yönetimi
- 📊 Gerçek zamanlı durum gösterimi
- 👥 Bağlı kullanıcı listesi (server)
- 📝 Renkli mesaj gösterimi
- ⏰ Zaman damgalı mesajlar
- 🔔 Sistem bildirimleri
- 📜 Log kayıtları

### Konsol Versiyonu:
- 💬 İki yönlü mesajlaşma
- 🔄 Çoklu client desteği (threading)
- ⚡ Gerçek zamanlı iletişim
- 🚪 Exit komutu ile çıkış

## 🔧 Teknik Detaylar

- **Port**: 8080 (değiştirilebilir)
- **Protokol**: TCP/IP
- **Threading**: Çoklu bağlantı desteği
- **GUI Framework**: Tkinter
- **Encoding**: UTF-8

## 📌 Notlar

- Her iki versiyonu da aynı port üzerinde çalıştıramazsınız
- Client bağlanmadan önce server çalışıyor olmalı
- Birden fazla client aynı anda bağlanabilir
- 'exit' komutu bağlantıyı sonlandırır

## 🎯 Geliştirme

Proje eğitim amaçlı hazırlanmıştır. TCP socket programlama ve GUI geliştirme öğrenmek için idealdir.

---
**Geliştirici**: Can Parmak
**Tarih**: 2025
