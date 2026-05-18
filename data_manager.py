import csv
import os
from datetime import datetime

FILE_NAME = "sensor_data.csv"

def save_sensor_data(temperature, humidity, status):
    
    file_exists = os.path.isfile(FILE_NAME)

    with open(FILE_NAME, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["Timestamp", "Temperature", "Humidity", "Status"])

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            temperature,
            humidity,
            status
        ])