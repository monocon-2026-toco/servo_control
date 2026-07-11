from gpiozero import AngularServo, Button
import time
from signal import pause

# サーボモーターの設定（image.pngの値をベースにしています）
servo = AngularServo(13, min_pulse_width=0.5/1000, min_angle=-90, \
                     max_pulse_width=2.4/1000, max_angle=90, \
                     frame_width=20.0/1000)

button = Button(23)

# 最初は-90度に移動させて、1秒後に信号を切る（初期状態のジッター対策）
servo.angle = -90
time.sleep(1)
servo.angle = None 

# 現在のサーボの状態を記憶する変数 (True = 90度 / False = -90度)
is_90_degrees = False

def toggle_servo():
    global is_90_degrees
    
    if not is_90_degrees:
        print("スイッチが押されました：90度へ回転します")
        servo.angle = 90
        time.sleep(0.8)     # ★サーボが90度まで回りきるのを待つ（必要に応じて調整）
        servo.angle = None  # ★ここで信号を「切る」ことでジッターを完全に止めます
        is_90_degrees = True
    else:
        print("スイッチが押されました：-90度へ回転します")
        servo.angle = -90
        time.sleep(0.8)     # ★同じく回りきるのを待つ
        servo.angle = None  # ★信号を切る
        is_90_degrees = False

button.when_pressed = toggle_servo

print("プログラム起動中... スイッチを押すとサーボが動きます（Ctrl+Cで終了）")

try:
    pause()
except KeyboardInterrupt:
    print("\nプログラムを終了します")
finally:
    servo.close()
