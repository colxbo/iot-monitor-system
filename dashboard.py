import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import csv

def animate(i):

    temperatures = []
    humidities = []

    try:
        with open("sensor_data.csv", "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                temperatures.append(float(row["Temperature"]))
                humidities.append(float(row["Humidity"]))

        temperatures = temperatures[-20:]
        humidities = humidities[-20:]

        plt.cla()

        plt.plot(temperatures, marker='o', label="Temperature")
        plt.plot(humidities, marker='o', label="Humidity")

        plt.xlabel("Last Readings")
        plt.ylabel("Values")
        plt.title("Real-Time IoT Monitoring")

        plt.legend()
        plt.grid(True)

    except Exception as e:
        print(e)

ani = FuncAnimation(plt.gcf(), animate, interval=3000)

plt.tight_layout()
plt.show()