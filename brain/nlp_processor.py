import re

def extraer_vector_sintomas(texto_completo):
    """
    Analiza el historial de la conversación y devuelve un vector para la ANN.
    Detecta presencia de síntomas y descarta negaciones (ej. "no tengo mareos").
    Orden del vector: [fatiga, palidez, unas_quebradizas, hormigueo, lengua_inflamada, mareos]
    """
    texto = texto_completo.lower()
    
    # Diccionario de acuerdo a las columnas de dataset_anemia.csv
    keywords = {
        "fatiga": ["cansancio", "fatiga", "agotado", "agotada", "débil", "sin fuerza", "cansado", "cansada", "fatigado", "fatigada"],
        "palidez": ["pálido", "palidez", "ojeras", "blanco", "sin color", "pálida"],
        "unas_quebradizas": ["uñas", "quebradizas", "uñas débiles", "uñas se rompen"],
        "hormigueo": ["hormigueo","hormiguea", "entumecimiento", "entumecida", "entumecido", "manos dormidas", "pies dormidos"],
        "lengua_inflamada": ["lengua", "inflamada", "glositis", "lengua roja", "lengua hinchada"],
        "mareos": ["mareo", "vértigo", "mareada", "mareado", "todo me da vueltas"]
    }
    
    # Lista de palabras que indican negación
    negaciones = ["no", "ningun", "ninguno", "ninguna", "ningún", "nada", "tampoco", "nunca", "sin"]
    
    vector = []
    orden_sintomas = ["fatiga", "palidez", "unas_quebradizas", "hormigueo", "lengua_inflamada", "mareos"]
    
    for sintoma in orden_sintomas:
        palabras = keywords[sintoma]
        valor_sintoma = 0
        
        for p in palabras:
            if p in texto:
                # --- Lógica de Negación ---
                # Extraemos los 20 caracteres previos a donde se encontró la palabra clave
                posicion = texto.find(p)
                inicio_ventana = max(0, posicion - 20)
                contexto_previo = texto[inicio_ventana:posicion]
                
                # Si hay una negación cerca, el síntoma sigue siendo 0
                if any(neg in contexto_previo.split() for neg in negaciones):
                    valor_sintoma = 0
                else:
                    valor_sintoma = 1
                    break # Si ya encontramos una afirmación, dejamos de buscar para este síntoma
        
        vector.append(valor_sintoma)
        
    return vector