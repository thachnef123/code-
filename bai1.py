import subprocess
import time
import random

# Hàm gửi lệnh ADB
def adb_command(command):
    subprocess.run(f"adb shell {command}", shell=True)

# 1. Hàm mở ứng dụng (Dùng Package Name)
# Facebook: com.facebook.katana
# TikTok: com.ss.android.ugc.trill
def open_app(package_name):
    print(f"Đang mở {package_name}...")
    adb_command(f"monkey -p {package_name} -c android.intent.category.LAUNCHER 1")

# 2. Hàm vuốt màn hình (mô phỏng lướt Newfeed)
def scroll_feed():
    # Tọa độ (x1, y1) là điểm bắt đầu vuốt (gần cuối màn hình)
    # Tọa độ (x2, y2) là điểm kết thúc vuốt (gần đầu màn hình)
    # Thời gian vuốt (duration) nên để ngẫu nhiên để tránh bị phát hiện là robot
    start_x = 500
    start_y = 1500
    end_x = 500
    end_y = 300
    duration = random.randint(300, 1000) # Thời gian vuốt từ 300ms đến 1000ms
    
    print("Đang lướt Newfeed...")
    adb_command(f"input swipe {start_x} {start_y} {end_x} {end_y} {duration}")

# --- BẮT ĐẦU CHẠY ---
if __name__ == "__main__":
    # Thay 'com.facebook.katana' bằng 'com.ss.android.ugc.trill' nếu muốn chạy TikTok
    app_package = "com.facebook.katana" 
    
    open_app(app_package)
    
    # Đợi 5 giây cho App mở hẳn lên
    time.sleep(5)
    
    # Lặp lại hành động lướt 5 lần
    for i in range(5):
        scroll_feed()
        # Nghỉ ngẫu nhiên từ 2 đến 5 giây giữa mỗi lần lướt (quan trọng để nuôi nick!)
        sleep_time = random.uniform(2, 5)
        print(f"Nghỉ {sleep_time:.2f} giây...")
        time.sleep(sleep_time)

    print("Hoàn thành kịch bản!")