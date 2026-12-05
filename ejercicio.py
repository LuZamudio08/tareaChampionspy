import numpy as np
import matplotlib.pyplot as plt


equipos = np.genfromtxt('equiposChampions.csv', delimiter=',', skip_header=1, usecols=0, dtype=str)


datos_numericos = np.genfromtxt('equiposChampions.csv', delimiter=',', skip_header=1, usecols=(2, 3, 4, 5, 6), dtype=int)


puntos = (datos_numericos[:, 0] * 3) + (datos_numericos[:, 1] * 1) + (datos_numericos[:, 2] * 0)


diferencia_goles = datos_numericos[:, 3] - datos_numericos[:, 4]


tabla = np.column_stack((equipos, puntos, diferencia_goles))

np.savetxt(
    'tabla_posiciones.csv', 
    tabla, 
    delimiter=',', 
    fmt='%s', 
    header='equipo,puntos,diferencia_goles', 
    comments=''
)


plt.figure(figsize=(12, 6))
plt.bar(equipos, puntos, color='royalblue', edgecolor='black')
plt.title('Puntos Obtenidos por Equipo - Champions League')
plt.xlabel('Equipo')
plt.ylabel('Puntos')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('puntos_equipos.png')
plt.close()