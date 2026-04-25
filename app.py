from flask import Flask, jsonify, render_template
from flask_mysqldb import MySQL

app = Flask(__name__)

mysql = MySQL(app)

#conexion a la BD tienda_db en mysql
app.config['MYSQL_HOST'] = "localhost"
app.config['MYSQL_USER'] = "root"
app.config['MYSQL_PASSWORD'] = ""
app.config['MYSQL_DB'] = "tienda_db"

@app.route('/testdb')
def test():
    cursor = mysql.connection.cursor()
    sql = "SELECT 1"
    cursor.execute(sql)
    return "conexion existosa!!!"



#ENDPOINT GET /categorias
@app.route('/categorias', methods=['GET'])
def listar_categorias():
    cursor = mysql.connection.cursor()
    sql = "SELECT id, nombre FROM categoria"
    cursor.execute(sql)
    datos = cursor.fetchall()

    if datos is None:
        msg = {
            "mensage": "No existe producto!!"
        }
        return jsonify(msg)
   
    categorias = []
    for fila in datos:
        categorias.append(
            {
                "id": fila[0],
                "nombre": fila[1]
            }
        )
    cursor.close()
    return jsonify(categorias)

# endpoint GET /productos/<id>
@app.route('/productos/<int:id>', methods=['GET'])
def producto_id(id):
    cursor = mysql.connection.cursor()
    sql = """SELECT id, nombre, precio, stock, categoria_id
             FROM producto
             WHERE id = %s"""
    cursor.execute(sql,(id,))
    datos = cursor.fetchone()

    if datos is None:
        msg = {
            "mensage": "No existe producto!!"
        }
        return jsonify(msg)
   
    productos = []
    productos.append(
        {
            "id": datos[0],
            "nombre": datos[1],
            "precio": float(datos[2]),
            "stock": datos[3],
            "categoria_id": datos[4]
        }
    )
    cursor.close()
    return jsonify(productos)
@app.route('/productos', methods=['GET'])
def listar_productos():
    cursor = mysql.connection.cursor()
    sql = """SELECT id, nombre, precio, stock, categoria_id
             FROM producto"""
    cursor.execute(sql)
    datos = cursor.fetchall()

    if datos is None:
        msg = {
            "mensage": "No existe producto!!"
        }
        return jsonify(msg)
   
    productos = []
    for fila in datos:
        productos.append(
            {
                "id": fila[0],
                "nombre": fila[1],
                "precio": float(fila[2]),
                "stock": fila[3],
                "categoria_id": fila[4]
            }
        )
    cursor.close()
    return jsonify(productos)   
@app.route('/producto_categoria', methods=['GET'])
def producto_con_categoria():
    cursor=mysql.connection.cursor()
    sql="""SELECT p.id, p.nombre, p.precio, p.stock, c.nombre
            FROM producto p
            JOIN categoria c on c.id=p.categoria_id"""
    cursor.execute(sql)
    datos=cursor.fetchall()
    productos=[]
    for fila in datos:
        productos.append(
                {
                "id": fila[0],
                "nombre": fila[1],
                "precio": float(fila[2]),
                "stock": fila[3],
                "categoria": fila[4]
            }
        )
    cursor.close()
    return jsonify(productos)
@app.route('/categoria/<int:id>', methods=['GET'])
def productos_por_categoria(id):
    cursor=mysql.connection.cursor()
    sql="""SELECT p.id, p.nombre, p.precio, p.stock, c.id
            FROM producto p
            JOIN categoria c on c.id=p.categoria_id
            WHERE c.id=%s"""
    cursor.execute(sql,(id,))
    datos=cursor.fetchall()
    productos=[]
    for fila in datos:
        productos.append(
            {
                "id":fila[0],
                "nombre":fila[1],
                "precio":float(fila[2]),
                "stock":fila[3],
                "categoria":fila[4]

            }
        )
    cursor.close()
    return jsonify(productos)
@app.route('/', methods=['GET'])
def html():
    return render_template('app.html')
@app.route('/productoCaro', methods=['GET'])
def productoCaro():
    cursor=mysql.connection.cursor()
    sql="""SELECT id, nombre, precio, stock, categoria_id
            FROM producto
            ORDER BY precio DESC
            LIMIT 1"""
    cursor.execute(sql)
    datos=cursor.fetchone()
    producto_caro=[]
    producto_caro.append(
        {
        "id":datos[0],
        "nombre":datos[1],
        "precio":float(datos[2]),
        "stock":datos[3],
        "categoria_id":datos[4]
        }
    )
    cursor.close()
    return jsonify(producto_caro)
@app.route('/productoPocoStock', methods=['GET'])
def productoPocoStock():
    cursor=mysql.connection.cursor()
    sql="""SELECT id, nombre, precio, stock, categoria_id
            FROM producto
            ORDER BY stock ASC
            LIMIT 1"""
    cursor.execute(sql)
    datos=cursor.fetchone()
    producto=[]
    producto.append(
        {
        "id":datos[0],
        "nombre":datos[1],
        "precio":float(datos[2]),
        "stock":datos[3],
        "categoria_id":datos[4]
        }
    )        
    cursor.close()
    return jsonify(producto)
@app.route('/cantidadProductosCategoria/<int:id>', methods=['GET'])
def cantidadProductosCategoria(id):
    cursor=mysql.connection.cursor()
    sql="""
            SELECT id, nombre, precio, stock, categoria_id
            FROM producto
            WHERE categoria_id=%s"""
    cursor.execute(sql,(id,))
    datos=cursor.fetchall()
    cantidad = len(datos)
    productos=[]
    for fila in datos:
        productos.append(
            {
            "id":fila[0],
            "nombre":fila[1],
            "precio":float(fila[2]),
            "stock":fila[3],
            "categoria_id":fila[4]
            }
        )
    cursor.close()
    return jsonify({"cantidad":cantidad,"productos": productos})  
if __name__ == "__main__":
    app.run(debug=True)