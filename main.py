
import sqlite3

conexion = sqlite3.connect("tienda.db")
cursor = conexion.cursor()

cursor.execute("DROP TABLE IF EXISTS productos")
cursor.execute("""
    CREATE TABLE productos (
        id INTEGER PRIMARY KEY,
        nombre TEXT,
        precio INTEGER
    )
""")
conexion.commit()

def obtener_productos():
    cursor.execute("SELECT * FROM productos")
    return {"productos": cursor.fetchall()}

def crear_producto(nombre, precio):
    cursor.execute("INSERT INTO productos (nombre, precio) VALUES (?, ?)", (nombre, precio))
    conexion.commit()
    return {"producto": nombre, "creado": True}

def actualizar_producto(id, precio_nuevo):
    cursor.execute("UPDATE productos SET precio = ? WHERE id = ?", (precio_nuevo, id))
    conexion.commit()
    return {"id": id, "precio_nuevo": precio_nuevo, "actualizado": True}

def eliminar_producto(id):
    cursor.execute("DELETE FROM productos WHERE id = ?", (id,))
    conexion.commit()
    return {"id": id, "eliminado": True}
  
