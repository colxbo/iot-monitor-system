import time
from colorama import init, Fore
from sensors import get_temperature, get_humidity
from alerts import check_temperature
from system_logger import save_log
from data_manager import save_sensor_data


init()

print(Fore.CYAN + "=== IoT Monitor System ===")

while True:
    temperature = get_temperature()
    humidity = get_humidity()

    status = check_temperature(temperature)

    message = (
        f"Temperature: {temperature}°C | "
        f"Humidity: {humidity}% | "
        f"{status}"
    )

    if "ALERTA" in status:
        print(Fore.RED + message)
    else:
        print(Fore.GREEN + message)

    save_log(message)
    save_sensor_data(temperature, humidity, status)

    time.sleep(3)