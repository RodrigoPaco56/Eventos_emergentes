from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Lista simple para guardar inscritos (temporal)
inscritos = []

@app.route('/')
def inicio():
    evento = {
        "nombre": "TechFest 2026",
        "descripcion": "Evento de tecnología, programación e innovación.",
        "fecha": "30 de Abril 2026",
        "lugar": "La Paz - Bolivia"
    }
    return render_template('index.html', evento=evento, inscritos=inscritos)

@app.route('/registro', methods=['GET', 'POST'])
def registro():
    if request.method == 'POST':
        nombre = request.form['nombre']
        email = request.form['email']
        telefono = request.form['telefono']

        inscritos.append({
            "nombre": nombre,
            "email": email,
            "telefono": telefono
        })

        return redirect(url_for('inicio'))

    return render_template('registro.html')

if __name__ == '__main__':
    app.run(debug=True)