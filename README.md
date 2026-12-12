**Language / Dil:** [EN](#network-diagnostic-and-tool-package) | [TR](#ağ-tanılama-ve-araç-paketi)

# Network Diagnostic and Tool Package

This project is a network diagnostic tool prepared for the CEN437 Network Programming course. It combines Python socket programming, machine information retrieval, Echo test, SNTP time query, local chat, socket settings, and error management features into a single graphical user interface.

## Project Goals

The project performs the following network programming tasks:

- Display the local machine's name, IP address, and network interfaces
- Perform TCP-based Echo client/server test
- Retrieve SNTP time information from `pool.ntp.org`
- Start a local chat in server or client mode
- Log chat messages to a file with timestamps
- Test socket timeout, send/receive buffer, and blocking/non-blocking settings
- Gracefully handle errors caused by invalid settings

## Project Structure

```text
netProg/
├── guı.py                 # Graphical user interface and tab management
├── socket_modules.py      # Network operations and module functions
├── chat_log.txt           # Chat messages log file with timestamps
├── images/                # Test screenshots for modules
└── README.md
```

## Requirements

- Python 3.x (version used in development environment: `3.13.5`)
- `ntplib` package (version used in development environment: `0.4.0`)
- Internet connection for SNTP time queries

To install the required package:

```bash
pip install ntplib==0.4.0
```

> Note: `socket`, `time` and `threading` are Python standard libraries; they do not need to be installed.

## Running

Open a terminal in the project directory and execute the following command:

```bash
python guı.py
```

## Modules and Usage

### 1. Machine Information

The `Get Information` button shows the local machine's hostname, IP address, and network interfaces in the log area.

![Machine Information test output](images/machine.png)

### 2. Echo Test

1. Enter a message in the **Test Message** field.
2. Press the `Run Test` button.
3. The application sends the message to the local Echo server, reads the returned message, and compares the two texts.

On successful operation, the message `Connection successful, data matches.` is displayed.

![Echo Test output](images/echo.png)

### 3. SNTP Time Check

Press the `Get Time from pool.ntp.org` button to send a request to the `pool.ntp.org` server. The application shows both the time received from the server and the local system time.

![SNTP Time Check output](images/SNTP.png)

### 4. Chat

The Chat module operates over a TCP connection on the local computer.

1. Start the application in two separate windows.
2. In the first window, press the `Start as Server` button.
3. Observe the log indicating that the server is waiting for a client.
4. In the second window, press the `Connect as Client` button.
5. After the connection is established, type a message and send it with the `Send` button.

Chat messages are displayed in the interface and also saved to the `chat_log.txt` file with timestamps.

![Chat server output](images/chat_1.png)

![Chat client output](images/chat_2.png)

### 5. Socket Settings

In this tab, timeout, send buffer (`send buffer`) and receive buffer (`receive buffer`) values can be configured.

1. Enter the desired valid values.
2. Press the `Apply & Save Settings` button.
3. The application applies the settings to the socket and displays the current values read from the operating system in the log area.

![Socket Settings output](images/socket.png)

### 6. Error Management

The `Trigger Setting Error` button deliberately uses invalid timeout and buffer values to demonstrate error handling. The application does not crash; it catches the error and writes an informative message to the log area.

Expected sample output:

```text
[Error] Failed to apply setting: Timeout value out of range
```

![Error Management output](images/error.png)

## Chat Log File

All messages sent and received in the Chat module are recorded in the `chat_log.txt` file with date/time stamps. This feature allows the chat history to be reviewed later.

![chat_log.txt example](images/chat_log.png)

## Design and Modularity

- `socket_modules.py`: Contains network connections, Echo, SNTP, Chat, settings testing, and error handling logic.
- `guı.py`: Manages the graphical user interface, tabs, user inputs, and log displays. This separation keeps the network logic independent from the UI, making the code more readable.
- The graphical user interface is user-friendly with a tabbed layout and a clearable log area. Writing chat logs to a file also adds an extra reporting feature to the project.

---

**Language / Dil:** [EN](#network-diagnostic-and-tool-package) | [TR](#ağ-tanılama-ve-araç-paketi)

# Ağ Tanılama ve Araç Paketi

Bu proje, CEN437 Ağ Programlama dersi için hazırlanmış bir ağ tanılama aracıdır. Python soket programlama, makine bilgisi alma, Echo testi, SNTP zaman sorgulama, yerel sohbet, soket ayarları ve hata yönetimi özelliklerini tek bir grafiksel kullanıcı arayüzünde birleştirir.

## Proje Amaçları

Proje aşağıdaki ağ programlama görevlerini yerine getirir:

- Yerel makinenin adını, IP adresini ve ağ arayüzlerini görüntüleme
- TCP tabanlı Echo istemci/sunucu testi gerçekleştirme
- `pool.ntp.org` üzerinden SNTP zaman bilgisini alma
- Sunucu veya istemci modunda yerel sohbet başlatma
- Sohbet mesajlarını zaman damgalarıyla bir dosyaya kaydetme
- Soket zaman aşımı (timeout), gönderme/alma arabelleği (buffer) ve blocking/non-blocking ayarlarını test etme
- Geçersiz ayarlardan kaynaklanan hataları düzgün bir şekilde yönetme

## Proje Yapısı

```text
netProg/
├── guı.py                 # Grafiksel kullanıcı arayüzü ve sekme yönetimi
├── socket_modules.py      # Ağ işlemleri ve modül fonksiyonları
├── chat_log.txt           # Zaman damgalı sohbet mesajları kayıt dosyası
├── images/                # Modüller için test ekran görüntüleri
└── README.md
```

## Gereksinimler

- Python 3.x (geliştirme ortamında kullanılan sürüm: `3.13.5`)
- `ntplib` paketi (geliştirme ortamında kullanılan sürüm: `0.4.0`)
- SNTP zaman sorguları için internet bağlantısı

Gerekli paketi yüklemek için:

```bash
pip install ntplib==0.4.0
```

> Not: `socket`, `time` ve `threading` Python standart kütüphaneleridir; ayrıca yüklenmelerine gerek yoktur.

## Çalıştırma

Proje dizininde bir terminal açın ve aşağıdaki komutu çalıştırın:

```bash
python guı.py
```

## Modüller ve Kullanım

### 1. Makine Bilgisi

`Get Information` düğmesi yerel makinenin ana bilgisayar adını (hostname), IP adresini ve ağ arayüzlerini günlük (log) alanında gösterir.

![Makine Bilgisi test çıktısı](images/machine.png)

### 2. Echo Testi

1. **Test Message** alanına bir mesaj girin.
2. `Run Test` düğmesine basın.
3. Uygulama mesajı yerel Echo sunucusuna gönderir, dönen mesajı okur ve iki metni karşılaştırır.

İşlem başarılı olduğunda `Connection successful, data matches.` mesajı görüntülenir.

![Echo Testi çıktısı](images/echo.png)

### 3. SNTP Zaman Kontrolü

`pool.ntp.org` sunucusuna istek göndermek için `Get Time from pool.ntp.org` düğmesine basın. Uygulama hem sunucudan alınan zamanı hem de yerel sistem zamanını gösterir.

![SNTP Zaman Kontrolü çıktısı](images/SNTP.png)

### 4. Sohbet (Chat)

Sohbet modülü yerel bilgisayar üzerinde TCP bağlantısı üzerinden çalışır.

1. Uygulamayı iki ayrı pencerede başlatın.
2. İlk pencerede `Start as Server` düğmesine basın.
3. Sunucunun bir istemci beklediğini belirten günlük kaydını gözlemleyin.
4. İkinci pencerede `Connect as Client` düğmesine basın.
5. Bağlantı kurulduktan sonra bir mesaj yazın ve `Send` düğmesi ile gönderin.

Sohbet mesajları arayüzde görüntülenir ve ayrıca zaman damgalarıyla `chat_log.txt` dosyasına kaydedilir.

![Sohbet sunucu çıktısı](images/chat_1.png)

![Sohbet istemci çıktısı](images/chat_2.png)

### 5. Soket Ayarları

Bu sekmede zaman aşımı (timeout), gönderme arabelleği (`send buffer`) ve alma arabelleği (`receive buffer`) değerleri yapılandırılabilir.

1. İstediğiniz geçerli değerleri girin.
2. `Apply & Save Settings` düğmesine basın.
3. Uygulama ayarları sokete uygular ve işletim sisteminden okunan güncel değerleri günlük alanında gösterir.

![Soket Ayarları çıktısı](images/socket.png)

### 6. Hata Yönetimi

`Trigger Setting Error` düğmesi, hata yönetimini göstermek için kasıtlı olarak geçersiz zaman aşımı ve arabellek değerleri kullanır. Uygulama çökmez; hatayı yakalar ve günlük alanına bilgilendirici bir mesaj yazar.

Beklenen örnek çıktı:

```text
[Error] Failed to apply setting: Timeout value out of range
```

![Hata Yönetimi çıktısı](images/error.png)

## Sohbet Kayıt Dosyası

Sohbet modülünde gönderilen ve alınan tüm mesajlar tarih/saat damgalarıyla `chat_log.txt` dosyasına kaydedilir. Bu özellik sohbet geçmişinin daha sonra incelenmesini sağlar.

![chat_log.txt örneği](images/chat_log.png)

## Tasarım ve Modülerlik

- `socket_modules.py`: Ağ bağlantılarını, Echo, SNTP, Sohbet, ayar testlerini ve hata yönetimi mantığını içerir.
- `guı.py`: Grafiksel kullanıcı arayüzünü, sekmeleri, kullanıcı girdilerini ve günlük görünümlerini yönetir. Bu ayrım, ağ mantığını kullanıcı arayüzünden bağımsız tutarak kodu daha okunabilir hale getirir.
- Grafiksel kullanıcı arayüzü sekmeli düzeni ve temizlenebilir günlük alanıyla kullanıcı dostudur. Sohbet kayıtlarının bir dosyaya yazılması da projeye ek bir raporlama özelliği kazandırır.
