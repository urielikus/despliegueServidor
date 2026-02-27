# app.py
from flask import Flask, jsonify, render_template_string
import os
import socket
from datetime import datetime

app = Flask(__name__)

# Obtener el puerto de la variable de entorno o usar 3000 por defecto
PORT = int(os.environ.get('PORT', 3000))
hostname = socket.gethostname()# Obtener el nombre del hostname
MI_NOMBRE = "Uriel Villalobos"  # Define tu nombre UNA SOLA VEZ

# Template HTML para visualización 
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Mi Servidor Flask</title>
    <meta charset="utf-8">
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; }
        .info { background: #f0f0f0; padding: 20px; border-radius: 5px; }
        h1 { color: #333; }
    </style>
</head>
<body>
    <div class="info">
        <h1>Información del Servidor</h1>
        <p><strong>Nombre del Servidor:</strong> {{ hostname }}</p>
        <p><strong>Hora del Sistema:</strong> {{ hora }}</p>
        <p><strong>Mensaje:</strong> App desplegada por {{nombre}}</p>
        <p><strong>Puerto:</strong> {{ puerto }}</p>
    </div>
</body>
</html>
'''

@app.route('/')
def index():
    """Ruta principal que devuelve JSON"""
    hora_actual = datetime.now().strftime("%A, %d de %B de %Y, %H:%M:%S")
    
    response = {
        'nombre_servidor': hostname,
        'hora_sistema': hora_actual,
        'mensaje_personalizado': f'App desplegada por {MI_NOMBRE}', 
        'puerto_actual': PORT
    }
    
    return jsonify(response)

@app.route('/html')
def html_view():
    """Ruta que devuelve HTML"""
    hora_actual = datetime.now().strftime("%A, %d de %B de %Y, %H:%M:%S")
    
    return render_template_string(
        HTML_TEMPLATE,
        hostname=hostname,
        hora=hora_actual,
        nombre=MI_NOMBRE ,
        puerto=PORT
    )

if __name__ == '__main__':
    print(f"Servidor corriendo en http://localhost:{PORT}")
    print(f"Hostname: {hostname}")
    app.run(host='0.0.0.0', port=PORT, debug=True)