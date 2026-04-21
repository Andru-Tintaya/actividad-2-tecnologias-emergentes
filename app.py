import os
from flask import Flask, render_template, request, redirect, url_for, flash
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = "nova_tech_secret_key"

# --- CONFIGURACIÓN DE SUPABASE ---
# Sustituye aquí directamente o usa variables de entorno en Render
SUPABASE_URL = "https://hes3pxfexmxl5kvljfwu.supabase.co" 
SUPABASE_KEY = "tu_secret_key_completa_aqui" # La que empieza con sb_secret...

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

@app.route('/')
def index():
    servicios = [
        {"icon": "bi-laptop", "nombre": "Desarrollo Web", "desc": "Sitios modernos y escalables con Flask."},
        {"icon": "bi-database-fill", "nombre": "Gestión de Datos", "desc": "Integración profesional con PostgreSQL."},
        {"icon": "bi-cpu", "nombre": "Automatización", "desc": "Optimización de procesos industriales y digitales."}
    ]
    return render_template('index.html', servicios=servicios)

@app.route('/contacto', methods=['GET', 'POST'])
def contacto():
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        email = request.form.get('email')
        mensaje = request.form.get('mensaje')

        # Insertar datos en Supabase
        try:
            data = {
                "nombre": nombre,
                "email": email,
                "mensaje": mensaje
            }
            supabase.table("contactos").insert(data).execute()
            return redirect(url_for('gracias', nombre=nombre))
        except Exception as e:
            # Esto imprimirá el error real en tu terminal de Mac
            print(f"ERROR DE SUPABASE: {e}") 
            return f"Error detallado: {e}"

    return render_template('contacto.html')

@app.route('/gracias')
def gracias():
    nombre = request.args.get('nombre', 'Visitante')
    return render_template('gracias.html', nombre=nombre)

if __name__ == '__main__':
    app.run(debug=True, port=8000)