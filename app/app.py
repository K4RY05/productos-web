from flask import Flask, render_template, request, redirect, url_for
from products import products

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html', products=products)

@app.route('/add', methods=['POST'])
def add_product():
    product = {
        "id": len(products) + 1,
        "nombre": request.form['nombre'],
        "precio": float(request.form['precio']),
        "stock": int(request.form['stock']),
        "activo": True
    }

    # IA basada en reglas
    if product["stock"] == 0:
        product["activo"] = False

    products.append(product)
    return redirect(url_for('index'))

@app.route('/toggle/<int:id>')
def toggle_product(id):
    for p in products:
        if p["id"] == id:
            p["activo"] = not p["activo"]
    return redirect(url_for('index'))

@app.route('/delete/<int:id>')
def delete_product(id):
    products[:] = [p for p in products if p["id"] != id]
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
