from flask import Flask, render_template, request, jsonify, session
import numpy as np
import joblib
import pandas as pd
import os
from tensorflow.keras.models import load_model

# Importaciones de servicios
from brain.nlp_processor import extraer_vector_sintomas
from services.ollama_service import consultar_ollama
from services.database_service import guardar_registro, init_db
from services.report_service import generar_cuerpo_reporte
from services.email_service import enviar_reporte_paciente

app = Flask(__name__)
app.secret_key = "clave_secreta_para_sesion" # ¡Indispensable para session!
init_db()

# Cargar modelos con rutas seguras
base_path = os.path.dirname(__file__)
model = load_model(os.path.join(base_path, "brain", "model_anemia.h5"))
preprocessor = joblib.load(os.path.join(base_path, "brain", "preprocessor.pkl"))
encoder_y = joblib.load(os.path.join(base_path, "brain", "encoder_y.pkl"))

@app.route('/')
def home():
    session.clear() # Limpiamos sesión al entrar de nuevo
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_msg = request.json.get("mensaje")
    
    # 1. Gestión de Memoria e Historial
    historial = session.get('historial', "") + " " + user_msg
    session['historial'] = historial

    # --- Procesamiento de síntomas ---
    from brain.nlp_processor import extraer_vector_sintomas
    vector = extraer_vector_sintomas(historial)
    
    # Imprimir para depuración
    print(f"DEBUG - Paciente: {session.get('nombre')} | Vector: {vector} | Suma: {sum(vector)}")

    # 2. Extraer Nombre y Email
    if not session.get('nombre') or session.get('nombre') == "Paciente":
        # Corregido: split solo acepta un separador, usamos una lógica más simple
        msg_lower = user_msg.lower()
        if "llamo" in msg_lower:
            session['nombre'] = msg_lower.split("llamo")[-1].strip().replace(".", "").capitalize()
        elif "soy" in msg_lower:
            session['nombre'] = msg_lower.split("soy")[-1].strip().replace(".", "").capitalize()
        else:
            session['nombre'] = "Paciente"
            
    if not session.get('email'):
        import re
        email_encontrado = re.search(r'[\w\.-]+@[\w\.-]+\.\w+', user_msg)
        if email_encontrado:
            session['email'] = email_encontrado.group(0)

    # 3. CONDICIÓN DE CIERRE (ANN)
    columnas_csv = ['fatiga', 'palidez', 'unas_quebradizas', 'hormigueo', 'lengua_inflamada', 'mareos']
    
    # Si sum(vector) >= 3 o ya preguntamos por casi todo, cerramos
    preguntados = session.get('preguntados', [])
    
    if sum(vector) >= 3 or len(preguntados) >= 5: 
        df_input = pd.DataFrame([vector], columns=columnas_csv)
        try:
            input_encoded = preprocessor.transform(df_input)
            prediction = model.predict(input_encoded)
            clase_detectada = encoder_y.categories_[0][np.argmax(prediction[0])]

            consejos = consultar_ollama(clase_detectada, session.get('nombre'))
            
            email_paciente = session.get('email', 'tu_correo@gmail.com')
            enviar_reporte_paciente(email_paciente, session.get('nombre'), clase_detectada, consejos)
            guardar_registro(session.get('nombre'), clase_detectada, consejos)
            
            nombre_final = session.get('nombre')
            session.clear() 
            return jsonify({
                "respuesta": f"Muchas gracias, {nombre_final}. He analizado tus síntomas y sugieren una posible **{clase_detectada}**. Revisa tu correo para el informe completo."
            })
        except Exception as e:
            print(f"Error ANN: {e}")
            return jsonify({"respuesta": "Hubo un error al procesar los datos. ¿Podrías repetirme tus síntomas?"})

    # 4. CONDICIÓN DE ENTREVISTA (PHI-3)
    sintomas_labels = [
        "cansancio o fatiga", "palidez en la piel", "uñas quebradizas", 
        "hormigueo en manos o pies", "lengua inflamada", "mareos"
    ]
    
    # Filtramos: síntomas que están en 0 Y que NO hemos preguntado aún
    faltantes = [s for s in sintomas_labels if s not in preguntados and vector[sintomas_labels.index(s)] == 0]

    if faltantes:
        proximo = faltantes[0]
        # Guardamos que ya se va a preguntar este síntoma
        preguntados.append(proximo)
        session['preguntados'] = preguntados
        
        instruccion_entrevista = (
            f"Tu nombre es Asistente Médico. Saluda brevemente a {session.get('nombre')}. "
            f"Tu única misión es preguntar si ha notado {proximo}. "
            f"Sé muy breve y no repitas preguntas anteriores."
        )
    else:
        instruccion_entrevista = "Informa al paciente que procederás con el análisis final."

    respuesta_ia = consultar_ollama("Evaluación en curso", session.get('nombre'), instruccion_entrevista)
    return jsonify({"respuesta": respuesta_ia})

if __name__ == "__main__":
    app.run(debug=True)