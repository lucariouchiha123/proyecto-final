from Flask import Flask, render_template, request, redirect, url_for, session, flash
import os

app = Flask(__name__)
app.secret_key = 'clave_secreta_reciclaje_123'

UPLOAD_FOLDER = 'static/uploads/'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

def validar_foto_reciclaje(filename):
    """
    Simulación de validación. 
    Acepta la foto si el nombre del archivo contiene palabras clave ecológicas.
    """
    nombre = filename.lower()
    palabras_clave = ['recicla', 'botella', 'plastico', 'carton', 'verde', 'lata', 'vidrio']
    return any(p in nombre for p in palabras_clave)

@app.route('/')
def index():
    # Inicializa los puntos en 0 si es un usuario nuevo
    if 'puntos' not in session:
        session['puntos'] = 0
    return render_template('index.html', puntos=session['puntos'])

@app.route('/subir', methods=['POST'])
def subir():
    if 'foto' not in request.files:
        flash('No se seleccionó ninguna foto.', 'error')
        return redirect(url_for('index'))
    
    file = request.files['foto']
    if file.filename == '':
        flash('Archivo no seleccionado.', 'error')
        return redirect(url_for('index'))
        
    if file:
        filename = file.filename
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Validar si la foto es verdadera o falsa
        if validar_foto_reciclaje(filename):
            session['puntos'] += 100  # Sumar puntos
            flash('¡Excelente! Foto validada con éxito. Has ganado +100 puntos. 🎉', 'success')
        else:
            # Enviar mensaje de intentar otra vez si la foto es falsa
            flash('La foto no parece contener reciclaje real. ¡Inténtalo otra vez! ❌', 'error')
            
        return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)