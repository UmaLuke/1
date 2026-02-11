import sqlite3

def poblar_base_datos():
    db_name = "usuarios.db"
    
    try:
        with sqlite3.connect(db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("PRAGMA foreign_keys = ON;")

            print("--- 1. LIMPIANDO DATOS ANTERIORES ---")
            # Borramos en orden inverso para no romper las Foreign Keys
            cursor.execute("DELETE FROM pedidos")
            cursor.execute("DELETE FROM productos")
            cursor.execute("DELETE FROM usuarios")
            # Reiniciamos los contadores de ID a 1
            cursor.execute("DELETE FROM sqlite_sequence") 
            print("Datos antiguos eliminados.")

            print("\n--- 2. CREANDO USUARIOS ---")
            usuarios = [
                ("Admin Jefe", "admin@local.com", "admin123", "admin"),
                ("Juan Perez", "juan@gmail.com", "pass123", "usuario"),
                ("Maria Lopez", "maria@hotmail.com", "pass456", "usuario"),
                ("Carlos Cocinero", "carlos@local.com", "work123", "empleado")
            ]
            cursor.executemany("""
                INSERT INTO usuarios (nombre, email, password, rol) 
                VALUES (?, ?, ?, ?)
            """, usuarios)
            print(f"-> Se insertaron {cursor.rowcount} usuarios.")

            print("\n--- 3. CREANDO PRODUCTOS ---")
            productos = [
                ("Hamburguesa Doble", 1200.50, 50),
                ("Papas Fritas", 600.00, 100),
                ("Gaseosa Cola", 400.00, 200),
                ("Lomo Completo", 1800.00, 30)
            ]
            cursor.executemany("""
                INSERT INTO productos (nombre, precio, stock) 
                VALUES (?, ?, ?)
            """, productos)
            print(f"-> Se insertaron {cursor.rowcount} productos.")

            print("\n--- 4. SIMULANDO PEDIDOS (La parte importante) ---")
            
            # --- CASO A: Juan pide una Hamburguesa para comer en el LOCAL ---
            
            # 1. Buscamos el ID de Juan
            cursor.execute("SELECT id FROM usuarios WHERE email = 'juan@gmail.com'")
            id_juan = cursor.fetchone()[0]

            # 2. Buscamos ID y PRECIO ACTUAL de la Hamburguesa
            cursor.execute("SELECT id, precio FROM productos WHERE nombre = 'Hamburguesa Doble'")
            prod_hamb = cursor.fetchone() # Devuelve (id, precio)
            id_producto_h = prod_hamb[0]
            precio_actual_h = prod_hamb[1]

            # 3. Insertamos el pedido usando el precio que acabamos de leer
            cursor.execute("""
                INSERT INTO pedidos (usuario_id, producto_id, precio, cantidad, estado, tipo_entrega, nro_mesa)
                VALUES (?, ?, ?, ?, 'pendiente', 'local', 5)
            """, (id_juan, id_producto_h, precio_actual_h, 1))
            print("-> Pedido Local creado: Juan pidió 1 Hamburguesa (Mesa 5).")

            # --- CASO B: Maria pide 2 Lomos para DELIVERY ---
            
            # 1. Buscamos ID de Maria
            cursor.execute("SELECT id FROM usuarios WHERE email = 'maria@hotmail.com'")
            id_maria = cursor.fetchone()[0]

            # 2. Buscamos ID y PRECIO del Lomo
            cursor.execute("SELECT id, precio FROM productos WHERE nombre = 'Lomo Completo'")
            prod_lomo = cursor.fetchone()
            id_producto_l = prod_lomo[0]
            precio_actual_l = prod_lomo[1]

            # 3. Insertamos pedido Delivery
            cursor.execute("""
                INSERT INTO pedidos (usuario_id, producto_id, precio, cantidad, estado, tipo_entrega, direccion_envio)
                VALUES (?, ?, ?, ?, 'cocinando', 'delivery', 'Av. Siempre Viva 742')
            """, (id_maria, id_producto_l, precio_actual_l, 2)) # Cantidad 2
            print("-> Pedido Delivery creado: Maria pidió 2 Lomos (A domicilio).")

            conn.commit()
            print("\n¡Base de datos poblada con éxito!")

    except sqlite3.Error as e:
        print(f"Error al poblar la base de datos: {e}")

if __name__ == "__main__":
    poblar_base_datos()