import pandas as pd
import numpy as np
import random

# script generador datos para entrenar ANN

def generar_dataset(n_muestras=2000):
    datos = []
    # Definimos los síntomas base por clase
    # Orden: [fatiga, palidez, unas_quebradizas, hormigueo, lengua_inflamada, mareos]
    
    for _ in range(n_muestras):
        clase = random.choice(['ferropenica', 'vitamina_b12', 'leve_inespecifica'])
        
        if clase == 'ferropenica':
            # Alta probabilidad en fatiga, palidez y uñas
            sintomas = [
                np.random.choice([1, 0], p=[0.9, 0.1]), # fatiga
                np.random.choice([1, 0], p=[0.8, 0.2]), # palidez
                np.random.choice([1, 0], p=[0.85, 0.15]), # uñas
                np.random.choice([1, 0], p=[0.1, 0.9]), # hormigueo (bajo)
                np.random.choice([1, 0], p=[0.1, 0.9]), # lengua (bajo)
                np.random.choice([1, 0], p=[0.3, 0.7])  # mareos
            ]
        elif clase == 'vitamina_b12':
            # Alta probabilidad en fatiga, hormigueo y lengua
            sintomas = [
                np.random.choice([1, 0], p=[0.85, 0.15]), # fatiga
                np.random.choice([1, 0], p=[0.4, 0.6]),  # palidez
                np.random.choice([1, 0], p=[0.1, 0.9]),  # uñas (bajo)
                np.random.choice([1, 0], p=[0.9, 0.1]),  # hormigueo
                np.random.choice([1, 0], p=[0.85, 0.15]), # lengua
                np.random.choice([1, 0], p=[0.4, 0.6])   # mareos
            ]
        else: # leve_inespecifica
            # Síntomas muy aleatorios o leves
            sintomas = [
                np.random.choice([1, 0], p=[0.6, 0.4]), # fatiga
                np.random.choice([1, 0], p=[0.2, 0.8]), # palidez
                np.random.choice([1, 0], p=[0.1, 0.9]), # uñas
                np.random.choice([1, 0], p=[0.1, 0.9]), # hormigueo
                np.random.choice([1, 0], p=[0.1, 0.9]), # lengua
                np.random.choice([1, 0], p=[0.6, 0.4])  # mareos
            ]
        
        sintomas.append(clase)
        datos.append(sintomas)

    columnas = ['fatiga', 'palidez', 'unas_quebradizas', 'hormigueo', 'lengua_inflamada', 'mareos', 'clase']
    df = pd.DataFrame(datos, columns=columnas)
    df.to_csv('dataset_anemia.csv', index=False)
    print(f"Dataset de {n_muestras} filas generado con éxito.")

if __name__ == "__main__":
    generar_dataset()