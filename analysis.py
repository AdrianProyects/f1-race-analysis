# 1. Importar las librerías necesarias
import os
import fastf1 as ff1
import matplotlib.pyplot as plt

# 2. Configurar caché
cache_dir = './cache'
if not os.path.exists(cache_dir):
    os.makedirs(cache_dir)
ff1.Cache.enable_cache('./cache') # Para guardar los datos descargados en la carpeta cache

# 3. Obtener datos de la carrera
session =  ff1.get_session(2023,'Spain','R')
session.load()

# 4. Filtrar vueltas 
laps_alo = session.laps.pick_driver('ALO')
laps_sai = session.laps.pick_driver('SAI')

# 5. Convertir tiempos a segundos
laps_alo['LapTime_seconds'] = laps_alo['LapTime'].dt.total_seconds()
laps_sai['LapTime_seconds'] = laps_sai['LapTime'].dt.total_seconds()

# 6. Crear gráfico
plt.figure(figsize=(12,6))
plt.plot(laps_alo['LapNumber'],laps_alo['LapTime_seconds'], label='ALONSO',color='blue')
plt.plot(laps_sai['LapNumber'],laps_sai['LapTime_seconds'], label='SAINZ',color='red')
plt.title("Alonso vs Sainz - Spain 2023")
plt.xlabel("Número de Vuelta")
plt.ylabel("Tiempo (segundos)")
plt.legend()
plt.grid(True)

plt.show()