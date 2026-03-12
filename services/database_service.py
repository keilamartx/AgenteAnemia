import sqlite3

def init_db():
    conn = sqlite3.connect('pacientes.db')
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS historial 
                      (id INTEGER PRIMARY KEY, nombre TEXT, prediccion TEXT, recomendaciones TEXT)''')
    conn.commit()
    conn.close()

def guardar_registro(nombre, prediccion, consejos):
    conn = sqlite3.connect('pacientes.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO historial (nombre, prediccion, recomendaciones) VALUES (?, ?, ?)", 
                   (nombre, prediccion, consejos))
    conn.commit()
    conn.close()