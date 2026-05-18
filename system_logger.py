from datetime import datetime

def save_log(message):
    with open("logs/system_logs.txt", "a", encoding="utf-8") as file:
        time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"[{time}] {message}\n")