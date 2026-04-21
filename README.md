Hyprland-CamMause 

Bu proje, CachyOS (Arch Linux) ve Hyprland (Wayland) üzerinde çalışan, kamera aracılığıyla renk takibi yaparak fare imlecini kontrol etmenizi sağlayan bir Python uygulamasıdır. Proje, özellikle Wayland ortamındaki koordinat ve yetkilendirme sorunlarını çözmek için özel mühendislik hileleri barındırır.
- Özellikler

    Hyprland Native Kontrol: Fare hareketleri için hyprctl kullanılarak Wayland uyumluluğu sağlanmıştır.

    Akıllı Hassasiyet (Sensitivity): Sinyal kazancı mantığıyla küçük hareketlerin ekranda büyük karşılıklar bulması sağlanmıştır.

    Yumuşatma (Smoothing): LERP (Lineer İnterpolasyon) algoritması ile fare titremeleri engellenmiştir.

    Tıklama Desteği: Nesne alanı (area) analizi ile Z-ekseni derinliği simüle edilerek tıklama özelliği eklenmiştir.

    Sıfırlama Hilesi (Reset Hack): Wayland'deki koordinat kaymalarını önlemek için -9999 resetleme yöntemi kullanılmıştır.

🛠️ Gereksinimler

Projenin çalışması için sisteminizde aşağıdaki paketlerin yüklü olması gerekir:

  Python 3.14+

  OpenCV & NumPy

  Hyprland (Sistem Kompozitörü)

  wlrctl (Tıklama işlemleri için)

🚀 Kurulum ve Çalıştırma

    Sistem Paketlerini Kurun:
    Bash

    sudo pacman -S python-opencv python-numpy wlrctl

    Depoyu Klonlayın:
    Bash

    git clone https://github.com/muhammedsadullahozturk-png/Hyprland-CamMause.git
    cd Hyprland-CamMause

    Uygulamayı Başlatın:
    Bash

    python main.py

🎮 Kullanım

    Kameraya mavi bir kapak veya benzeri bir renkli nesne gösterin.

    Nesneyi hareket ettirdikçe fare imleci ekranda hareket edecektir.

    Nesneyi kameraya doğru yaklaştırdığınızda (alan büyüdüğünde) sol tıklama gerçekleşir.

    Çıkış yapmak için görüntü penceresi üzerindeyken 'q' tuşuna basın.

🔧 Teknik Detaylar (Mühendislik Notları)

Proje içerisinde fare hareketleri, bağıl (relative) hareketleri mutlak (absolute) konuma çeviren bir mantıkla çalışır. hyprctl dispatch movecursor -9999 -9999 komutuyla imleç önce sol üst köşeye çekilir, ardından hedeflenen piksel değerine kadar itilir. Bu yöntem, Wayland'in güvenlik kısıtlamalarını aşmak için geliştirilmiş hibrit bir çözümdür.
Geliştirici

    Muhammed Sadullah Öztürk - Fırat Üniversitesi Bilgisayar Mühendisliği Öğrencisi
