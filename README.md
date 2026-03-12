# Agente Inteligente para Apoyo al Diagnóstico de Anemia

Este es un sistema experto que combina **Procesamiento de Lenguaje Natural (Phi3)** y una **Red Neuronal Artificial (ANN)** para identificar posibles tipos de anemia basándose en síntomas reportados por el usuario en un chat.


## Características
- **Interfaz de Chat:** Comunicación fluida y empática mediante lenguaje natural.
- **Cerebro ANN:** Clasificación precisa basada en un modelo entrenado con TensorFlow.
- **Entrevista Guiada:** La IA identifica síntomas faltantes y pregunta por ellos.
- **Reporte Automático:** Envío de resultados y recomendaciones al correo del paciente.
- **Base de Datos:** Almacenamiento local de historiales clínicos en SQLite.


## 🛠️ Instalación

1. **Instalación de Ollama (Servidor de IA Local)**
Ollama es el motor que permite ejecutar el modelo de lenguaje Phi-3 de forma privada y local.
Descarga: Ve a ollama.com y descarga la versión para tu sistema operativo.
Instalación: Ejecuta el instalador y asegúrate de que el icono de la "llama" aparezca en tu barra de tareas.
Descarga del Modelo: Abre una terminal (CMD o PowerShell) y ejecuta el siguiente comando para descargar el cerebro del asistente:
   ```bash
   ollama pull phi3:latest

2. **Configuración del Entorno de Python**
El proyecto utiliza Python para gestionar la lógica web y la red neuronal.
Crear Entorno Virtual: Abre la carpeta del proyecto en tu terminal y crea un entorno para aislar las librerías:
   ```bash
   python -m venv venv

3. **Activar Entorno**
Una vez creado el entorno, actívalo:
   ```bash
   En Windows: venv\Scripts\activate.bat
   En Mac/Linux: source venv/bin/activate

5. **Clonar el proyecto e instalar dependencias:**
   ```bash
   pip install -r requirements.txt

## ⚙️ Configuración

Sigue estos pasos para configurar el entorno y ejecutar el agente inteligente en tu máquina local:

### 1. Configurar Variables de Entorno
LLena el archivo `.env` en la raíz del proyecto para gestionar las credenciales de envío de correo:

`EMAIL_USER=tu_correo@gmail.com`

`EMAIL_PASS=tu_contraseña_de_aplicacion`

Nota: La contraseña debe ser una "Contraseña de Aplicación" generada desde la configuración de seguridad de tu cuenta de Google.

### 2. Preparar el "Cerebro" (Red Neuronal Artificial)
Antes de iniciar el chat, es necesario procesar el dataset y entrenar el modelo de clasificación. El sistema utiliza una arquitectura de Red Neuronal Artificial (ANN) para correlacionar los 6 síntomas clave con el tipo de anemia correspondiente.

**Pasos para el entrenamiento:**
1. Asegúrate de que el archivo `data/dataset_anemia.csv` esté presente.
2. Ejecuta el script de entrenamiento:
   ```bash
   python brain/train_ann.py

### 3. Ejecutar el Agente
Para que el sistema funcione correctamente, se deben iniciar dos servicios en paralelo: el motor de inteligencia artificial local (**Ollama**) y el servidor web (**Flask**).

**Cargar modelo de lenguaje (Ollama):**
1. Abre una terminal independiente y ejecuta el modelo Phi-3:
   ```bash
   ollama run phi3:latest
2. En la terminal principal del proyecto, con el entorno virtual activo, ejecuta:
   ```bash
   python app.py

### 4. Acceso al Sistema
Una vez que el servidor indique que está en ejecución, abre tu navegador web preferido e ingresa a la siguiente dirección local:

URL: http://127.0.0.1:5000


### Requisitos Técnicos (requirements.txt)
Es indispensable contar con las siguientes librerías instaladas para garantizar la compatibilidad entre la ANN y el procesamiento de lenguaje natural:

flask>=3.0.0

requests>=2.31.0

python-dotenv>=1.0.0

tensorflow>=2.15.0

pandas>=2.1.0

numpy>=1.26.0

scikit-learn>=1.3.0

joblib>=1.3.0

---

## 📚 Documentación de Scripts

### Carpeta `brain/`
* **`nlp_processor.py`**: "Traductor". Escanea el texto del chat buscando palabras clave y las convierte en un vector numérico ($[1, 0, 1, ...]$) que la Red Neuronal puede entender.
* **`train_ann.py`**: Script de entrenamiento. Toma los datos del CSV, define la arquitectura de la red neuronal, la entrena y guarda el modelo (`model_anemia.h5`) y los escaladores (`preprocessor.pkl`).
* **`model_anemia.h5`**: El archivo que contiene las neuronas "entrenadas" y sus pesos.

### Carpeta `data/`
* **`dataset_anemia.csv`**: El conjunto de datos con ejemplos de síntomas y sus diagnósticos correspondientes.
* **`generar_data.py`**: Script útil para crear datos sintéticos (de prueba) para mejorar el entrenamiento del modelo.

### Carpeta `services/`
* **`database_service.py`**: Maneja todas las operaciones con **SQLite**. Crea la tabla `historial` y guarda los registros de cada paciente.
* **`email_service.py`**: Utiliza el protocolo SMTP para conectarse a tu servidor de correo y enviar el reporte final.
* **`ollama_service.py`**: Gestiona la conexión con el modelo Phi3. Se encarga de la empatía del bot y de transformar instrucciones médicas en lenguaje natural.
* **`report_service.py`**: Un formateador de texto. Toma los resultados de la IA y los convierte en un diseño HTML elegante para el cuerpo del correo.

### Carpeta `templates/`
* **`index.html`**: Contiene el diseño del chat, los estilos CSS y el JavaScript que permite hablar con el servidor sin recargar la página.

### Raíz
* **`app.py`**: Recibe las peticiones del chat, coordina a los servicios, llama a la ANN y maneja la lógica de la sesión (memoria) del usuario.

---

## Créditos y Autoría

Este proyecto fue desarrollado como parte de un proyecto académico en el área de **Agentes Inteligentes**.

* **Desarrollador Principal:** Keila Martinez
* **Tecnologías Clave:** Redes Neuronales Artificiales (ANN), Procesamiento de Lenguaje Natural (NLP), Flask, Ollama (Phi-3).

---

## Aviso Legal

Este sistema es un **prototipo con fines educativos** y de apoyo a la detección temprana. No debe considerarse bajo ninguna circunstancia como un diagnóstico médico definitivo. Siempre se recomienda la consulta con un profesional de la salud y la realización de estudios clínicos de laboratorio (Biometría Hemática) para confirmar cualquier resultado.
