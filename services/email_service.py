import os
import smtplib
from dotenv import load_dotenv
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Cargar las variables del archivo .env
load_dotenv()

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
# Leer desde las variables de entorno
EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASS = os.getenv("EMAIL_PASS")

def enviar_reporte_paciente(destinatario, nombre_paciente, diagnostico, recomendaciones):
    if not EMAIL_USER or not EMAIL_PASS:
        print("Error: Credenciales de correo no configuradas en .env")
        return False

    try:
        mensaje = MIMEMultipart()
        mensaje['From'] = EMAIL_USER
        mensaje['To'] = destinatario
        mensaje['Subject'] = f"Reporte de Evaluación Clínica - {nombre_paciente}"

        # Cuerpo del correo en formato HTML
        cuerpo = f"""
        <html>
        <body>
            <h2>Hola, {nombre_paciente}</h2>
            <p>Gracias por completar la evaluación con nuestro asistente inteligente.</p>
            <hr>
            <h3>Resultado Orientativo:</h3>
            <p><b>{diagnostico}</b></p>
            
            <h3>Recomendaciones Generales:</h3>
            <p>{recomendaciones}</p>
            
            <br>
            <p><i>Nota: Este reporte es generado por una IA y no sustituye la opinión de un médico profesional. Por favor, agenda una cita para confirmar estos resultados.</i></p>
        </body>
        </html>
        """
        
        mensaje.attach(MIMEText(cuerpo, 'html'))

        # Conexión al servidor y envío
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(EMAIL_USER, EMAIL_PASS)
        server.sendmail(EMAIL_USER, destinatario, mensaje.as_string())
        server.quit()
        return True
    except Exception as e:
        print(f"Error: {e}")
        return False
