def generar_cuerpo_reporte(nombre, vector, diagnostico, consejos_ollama):
    # Traducir el vector [1, 0, 1, 0] a palabras legibles
    sintomas_nombres = ["Fatiga", "Palidez", "Pica (deseo de comer hielo/tierra)", "Hormigueo en extremidades"]
    detectados = [sintomas_nombres[i] for i, v in enumerate(vector) if v == 1]
    no_detectados = [sintomas_nombres[i] for i, v in enumerate(vector) if v == 0]

    reporte_html = f"""
    <div style="font-family: Arial, sans-serif; color: #333; line-height: 1.6;">
        <h2 style="color: #2c3e50;">Reporte de Evaluación Clínica Inteligente</h2>
        <p>Estimado(a) <strong>{nombre}</strong>,</p>
        
        <div style="background-color: #f8f9fa; padding: 15px; border-left: 5px solid #27ae60;">
            <p><strong>Resultado de la IA:</strong> {diagnostico}</p>
        </div>

        <h3>Sintomatología Analizada:</h3>
        <ul>
            <li><strong>Síntomas detectados:</strong> {', '.join(detectados) if detectados else 'Ninguno'}</li>
            <li><strong>Síntomas ausentes:</strong> {', '.join(no_detectados)}</li>
        </ul>

        <h3>Análisis y Recomendaciones:</h3>
        <p style="white-space: pre-wrap;">{consejos_ollama}</p>

        <p style="font-size: 0.9em; color: #7f8c8d; margin-top: 20px;">
            <em>Aviso legal: Este documento fue generado por un asistente de Inteligencia Artificial (Red Neuronal + Llama3) y tiene carácter orientativo. No sustituye una consulta médica presencial ni análisis clínicos de laboratorio.</em>
        </p>
    </div>
    """
    return reporte_html