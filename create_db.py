import sqlite3

def crear_base_datos():
    db_name = "usuarios.db"
    
    try:
        with sqlite3.connect(db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("PRAGMA foreign_keys = ON;")
            
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL,
                rol TEXT NOT NULL CHECK(rol IN ('admin', 'usuario', 'empleado')),
                fecha_registro TEXT DEFAULT (datetime('now', 'localtime'))
            )
            """)

            cursor.execute("""
            CREATE TABLE IF NOT EXISTS productos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                precio REAL NOT NULL,
                stock INTEGER NOT NULL
            )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS pedidos (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    usuario_id INTEGER NOT NULL,
                    producto_id INTEGER NOT NULL,
                    precio REAL NOT NULL,
                    cantidad INTEGER NOT NULL,
                    fecha_pedido TEXT DEFAULT (datetime('now', 'localtime')),
                    estado TEXT NOT NULL CHECK(estado IN ('pendiente', 'cocinando', 'enviado', 'entregado', 'cancelado')),
                    tipo_entrega TEXT NOT NULL CHECK(tipo_entrega IN ('local', 'delivery')),
                    direccion_envio TEXT,
                    nro_mesa INTEGER,                          
                    FOREIGN KEY (usuario_id) REFERENCES usuarios(id),
                    FOREIGN KEY (producto_id) REFERENCES productos(id)
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS insumos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                stock INTEGER NOT NULL,
                unidad_medida TEXT NOT NULL CHECK(unidad_medida IN ('kg', 'gr', 'litros', 'ml', 'unidades')),
                stock_minimo REAL DEFAULT 5                    
                )
            """)

            print(f"Base de datos '{db_name}' creada/verificada correctamente.")
            
    except sqlite3.Error as e:
        print(f"Ocurrió un error con la base de datos: {e}")

if __name__ == "__main__":
    crear_base_datos()