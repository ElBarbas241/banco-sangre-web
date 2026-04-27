from flask import Flask, render_template, request
import csv # <--- Nueva herramienta para manejar archivos

app = Flask(__name__)

@app.route('/')
def inicio():
    return render_template('Registro.html')

@app.route('/registrar', methods=['POST'])
def registrar():
    nombre = request.form.get('nombre')
    sangre = request.form.get('tipo_sangre')
    correo = request.form.get('correo')

    # Guardamos los datos en un archivo llamado 'donantes.csv'
    # 'a' significa "append" (añadir al final del archivo sin borrar lo anterior)
    with open('donantes.csv', mode='a', newline='', encoding='utf-8') as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow([nombre, sangre, correo])

   # ... (esto va al final de la función registrar)
    print(f"✅ Guardado en archivo: {nombre}")
    
    # Cambiamos el 'return' para que use el nuevo HTML y le pase el nombre
    return render_template('gracias.html', nombre=nombre)
if __name__ == '__main__':
    # host='0.0.0.0' permite que otros dispositivos se conecten
    app.run(debug=True, host='0.0.0.0')