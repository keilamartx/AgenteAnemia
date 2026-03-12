import requests

def consultar_ollama(clase_detectada, nombre_paciente, instruccion_manual=""):
    url = "http://localhost:11434/api/generate"
    
    # 1. Definir el contexto según el estado de la evaluación
    if instruccion_manual:
        contexto = instruccion_manual
    else:
        contexto = (
            f"Actúa como un hematólogo profesional especialista en el diagnóstico de anemia, Tu nombre es 'Asistente Anemia'. El paciente {nombre_paciente} "
            f"ha sido diagnosticado preliminarmente con {clase_detectada}. "
            f"Explica brevemente qué significa, da 3 consejos prácticos y "
            f"recomienda una biometría hemática."
        )

    payload = {
        "model": "phi3:latest",
        "prompt": contexto,
        "stream": False,
        "options": {
            "temperature": 0.4, # Un poco más bajo para mayor seriedad
            "num_predict": 150  # Respuestas directas y no tan largas
        }
    }

    # 2. Bloque de ejecución con protección de errores
    try:
        response = requests.post(url, json=payload, timeout=300)
        response.raise_for_status() 
        
        datos = response.json()
        
        if 'response' in datos:
            return datos['response']
        else:
            print(f"Ollama respondió sin el campo 'response': {datos}")
            return "Entiendo. ¿Podrías darme más detalles sobre cómo te has sentido?"

    except requests.exceptions.ConnectionError:
        print("ERROR: No se pudo conectar con Ollama. Verifica 'ollama serve'.")
        return "Lo siento, mi módulo de lenguaje está desconectado. ¿Podemos reintentar?"
    except Exception as e:
        print(f"ERROR inesperado en Ollama Service: {e}")
        return "Tuve un pequeño problema al procesar la información. Continuemos con la entrevista."