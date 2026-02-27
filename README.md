Paso 1: Instalar Python

Windows: Descargar e instalar desde https://www.python.org/downloads/
Mac: Python ya viene instalado, verificar en Terminal con python3 --version
Crear una carpeta llamada Tarea_6
Paso 2: Descargar archivos en carpeta Tarea_6

Descargar app.py y requirements.txt del repositorio y colocarlos en dicha carpeta.

Paso 3: Instalar dependencias

Abrir terminal en la carpeta donde están los archivos y ejecutar:

Windows:

text
pip install -r requirements.txt
Mac:

text
pip3 install -r requirements.txt
Paso 4: Ejecutar servidor

En la misma terminal ejecutar:

Windows:

text
python app.py
Mac:

text
python3 app.py
Paso 5: Probar

Abrir navegador y visitar:

http://localhost:3000/html
Usar puerto diferente (opcional)

Windows (Command Prompt):

text
set PORT=5000
python app.py
Mac:

text
PORT=5000 python3 app.py
Detener servidor

Presionar Ctrl + C en la terminal.





por:Uriel Villalobos
