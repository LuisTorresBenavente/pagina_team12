from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Página de inicio
@app.route('/')
def index():
    return render_template('index.html')

# Login
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        return redirect(url_for('index'))
    return render_template('login.html')

# Registro
@app.route('/register', methods=['POST'])
def register():
    nombre = request.form.get('nombre')
    apellido = request.form.get('apellido')
    email = request.form.get('email')
    password = request.form.get('password')
    fecha_nacimiento = request.form.get('fecha_nacimiento')
    dni = request.form.get('dni')
    direccion = request.form.get('direccion')
    return redirect(url_for('login'))

# Página general con todos los productos
@app.route('/productos')
def productos():
    return render_template('productos.html')

# Productos Carne de Res
@app.route('/productos_res')
def productos_res():
    return render_template('productos_res.html')

# Productos Carne de Cerdo
@app.route('/productos_cerdo')
def productos_cerdo():
    return render_template('productos_cerdo.html')

# Productos Carne de Pollo
@app.route('/productos_pollo')
def productos_pollo():
    return render_template('productos_pollo.html')

# Carrito
@app.route('/carrito')
def carrito():
    return render_template('carrito.html')

# Métodos de pago
@app.route('/pagos')
def pagos():
    return render_template('pagos.html')

# ✅ Página Nosotros (debe ir antes del if __name__ == '__main__')
@app.route('/nosotros')
def nosotros():
    return render_template('nosotros.html')


if __name__ == '__main__':
    app.run(debug=True)
