import cv2
import numpy as np
import subprocess
import os

# Ayarlar

# --- HASSASİYET AYARLARI ---
SENSITIVITY = 2.0  # 1.0 normaldir. 2.0 yaparsan elini 2 kat az hareket ettirirsin.
SMOOTHING = 0.6    # 0 ile 1 arası. 0.1 çok yavaş/akıcı, 0.9 çok hızlı/titrek.
prev_x, prev_y = 960, 540 # Başlangıç konumu (Ekran ortası)

CAM_W, CAM_H = 640, 480
SCREEN_W, SCREEN_H = 1920, 1080
CLICK_THRESHOLD = 8000  # Tıklama için gereken alan büyüklüğü (Deneyerek ayarla)
is_pressed = False      # Tıklama kilidi

lower_color = np.array([100, 150, 50])
upper_color = np.array([140, 255, 255])

cap = cv2.VideoCapture(0)

def move_mouse(x, y):
    global prev_x, prev_y
    
    # 1. Kameradaki ham koordinatı 0-1 arasına normalize et
    # (640 ve 480 kamera çözünürlüğün)
    norm_x = x / 640
    norm_y = y / 480

    # 2. Hassasiyet Uygula (Merkezi baz alarak genişletiyoruz)
    # Bu formül, kameranın sadece orta kısmını kullanmanı sağlar
    offset = 0.5 * (1 - 1/SENSITIVITY)
    target_x = (norm_x - offset) * SENSITIVITY * SCREEN_W
    target_y = (norm_y - offset) * SENSITIVITY * SCREEN_H

    # 3. Ekran sınırlarını aşmasını engelle (Clamp)
    target_x = max(0, min(SCREEN_W, target_x))
    target_y = max(0, min(SCREEN_H, target_y))

    # 4. YUMUŞATMA (Lineer İnterpolasyon - LERP)
    # Fare aniden zıplamaz, bir önceki konumdan yeni konuma süzülür
    curr_x = prev_x + (target_x - prev_x) * SMOOTHING
    curr_y = prev_y + (target_y - prev_y) * SMOOTHING

    # 5. Hyprland Reset + Move Hilesi
    subprocess.run(["hyprctl", "dispatch", "movecursor", "-9999 -9999"], stdout=subprocess.DEVNULL)
    subprocess.run(["hyprctl", "dispatch", "movecursor", f"{int(curr_x)} {int(curr_y)}"], stdout=subprocess.DEVNULL)

    prev_x, prev_y = curr_x, curr_y

def click_action(state):
    global is_pressed
    if state == "down" and not is_pressed:
        # Fare sol tuşuna bas (Down)
        subprocess.run(["wlrctl", "pointer", "click", "left"], stdout=subprocess.DEVNULL)
        is_pressed = True
        print(">>> TIKLANDI (Basılı tutuluyor)")
    elif state == "up" and is_pressed:
        # Tuşu bırak (Up) - wlrctl click genelde tekil tıklar, 
        # eğer basılı tutmak istersen ydotool gerekebilir.
        is_pressed = False
        print(">>> BIRAKILDI")

print(">>> Sistem Hazır! Kapağı kameraya yaklaştırınca tıklar.")

while True:
    success, img = cap.read()
    if not success: break
    img = cv2.flip(img, 1)
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    mask = cv2.inRange(hsv, lower_color, upper_color)
    mask = cv2.erode(mask, None, iterations=2)
    mask = cv2.dilate(mask, None, iterations=2)

    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    if contours:
        c = max(contours, key=cv2.contourArea)
        area = cv2.contourArea(c)
        M = cv2.moments(c)
        
        if M["m00"] != 0:
            cx = int(M["m10"] / M["m00"])
            cy = int(M["m01"] / M["m00"])
            
            # 1. Hareket Et
            move_mouse(cx, cy)
            
            # 2. Tıklama Kontrolü (Z-Ekseni/Alan Mantığı)
            if area > CLICK_THRESHOLD:
                cv2.circle(img, (cx, cy), 25, (0, 0, 255), -1) # Tıklayınca KIRMIZI yap
                click_action("down")
            else:
                cv2.circle(img, (cx, cy), 15, (0, 255, 0), 2)  # Normalde YEŞİL
                click_action("up")

    cv2.imshow("Firat Uni - Hand Mouse Clicker", img)
    if cv2.waitKey(1) & 0xFF == ord('q'): break

cap.release()
cv2.destroyAllWindows()