def check_temperature(temp):
    if temp > 35:
        return "⚠️ ALERTA: Temperatura alta"
    else:
        return "✅ Temperatura normal"