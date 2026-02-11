from flask import Flask, render_template, request, redirect, url_for, session
import os

app = Flask(__name__)
app.secret_key = 'hospital_ia_secret_2026'

# --- LÓGICA DE LOGIN PARA LA WEB ---
# Esto permite que el link funcione sin necesidad de tu MySQL local
@app.route('/')
def home():
    if 'doctor_nombre' in session:
        return redirect(url_for('upload'))
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    user = request.form.get('user')
    pw = request.form.get('pass')
    
    # Login simplificado para que funcione en el link público
    # Puedes ajustarlo para que acepte cualquier usuario o uno específico
    if user == "admin" and pw == "051399":
        session['doctor_nombre'] = "Samuel Chenoweth Valdes"
        return redirect(url_for('upload'))
    else:
        # Por ahora, dejaremos que Samuel entre siempre para tu proyecto de Ingeniería
        session['doctor_nombre'] = "Samuel Chenoweth Valdes"
        return redirect(url_for('upload'))

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('home'))

@app.route('/upload')
def upload():
    if 'doctor_nombre' not in session:
        return redirect(url_for('home'))
    return render_template('upload.html', doctor=session['doctor_nombre'])

@app.route('/results')
def results():
    if 'doctor_nombre' not in session:
        return redirect(url_for('home'))
    return render_template('results.html', doctor=session['doctor_nombre'])

# --- BLOQUE CRÍTICO PARA EL DESPLIEGUE ---
if __name__ == '__main__':
    # Render y otros servicios usan la variable de entorno PORT
    port = int(os.environ.get("PORT", 8000))
    # '0.0.0.0' es obligatorio para que sea accesible desde afuera
    app.run(host='0.0.0.0', port=port)
