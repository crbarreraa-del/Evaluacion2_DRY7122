from flask import Flask, request
import sqlite3

app = Flask(__name__)

# Nombre de la base de datos que aparecerá en tu escritorio
db_name = 'usuarios.db'

def init_db():
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    cursor.execute('CREATE TABLE IF NOT EXISTS users (username TEXT, password TEXT)')
    
    # Aquí pones los nombres de los integrantes de tu grupo
    integrantes = [('Juan_Perez', 'pass123'), ('Diego_Soto', 'abc456')]
    
    cursor.executemany('INSERT INTO users VALUES (?,?)', integrantes)
    conn.commit()
    conn.close()
    print("Base de datos 'usuarios.db' creada en el Escritorio.")

@app.route("/")
def index():
    return "<h1>Servidor Flask: Control de Credenciales Operativo</h1>"

@app.route("/login", methods=['POST'])
def login():
    user = request.form.get('username')
    pasw = request.form.get('password')
    
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE username=? AND password=?', (user, pasw))
    result = cursor.fetchone()
    conn.close()
    
    if result:
        return f"Bienvenido {user}. Acceso concedido."
    else:
        return "Acceso denegado.", 401

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)