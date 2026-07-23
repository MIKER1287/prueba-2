import sqlite3
from flask import Flask, render_template, request, redirect, url_for, flash
from werkzeug.security import generate_password_hash

app = Flask(__name__)
app.secret_key = 'tu_clave_secreta_aqui'

def init_db():
    with sqlite3.connect('database.db') as conn:
        with open('schema.sql') as f:
            conn.executescript(f.read())

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        nombre = request.form['nombre']
        usuario = request.form['usuario']
        password = request.form['password']
        cargo = request.form['cargo']
        
        hashed_password = generate_password_hash(password)
        
        try:
            with sqlite3.connect('database.db') as conn:
                cursor = conn.cursor()
                cursor.execute(
                    "INSERT INTO usuarios (nombre, usuario, password, cargo) VALUES (?, ?, ?, ?)",
                    (nombre, usuario, hashed_password, cargo)
                )
                conn.commit()
            flash('¡Usuario registrado exitosamente!', 'success')
            return redirect(url_for('index'))
        except sqlite3.IntegrityError:
            flash('El nombre de usuario ya existe.', 'error')
            
    return render_template('index.html')

@app.route('/usuarios')
def consultar_usuarios():
    with sqlite3.connect('database.db') as conn:
        conn.row_factory = sqlite3.Row  # Permite acceder a las columnas por nombre
        cursor = conn.cursor()
        cursor.execute("SELECT id, nombre, usuario, cargo FROM usuarios")
        registros = cursor.fetchall()
    return render_template('usuarios.html', usuarios=registros)

if __name__ == '__main__':
    init_db()
    app.run(debug=True)