import sqlite3

def ver_pedidos():
    try:
        with sqlite3.connect("usuarios.db") as conn:
            cursor = conn.cursor()
            
            print("\n--- REPORTE DE VENTAS ---")
            
            # SQL con JOINS:
            # Unimos la tabla PEDIDOS (p)
            # con USUARIOS (u) para saber el nombre del cliente
            # y con PRODUCTOS (pr) para saber qué compró
            query = """
            SELECT 
                p.id,
                p.fecha_pedido,
                u.nombre,
                pr.nombre,
                p.cantidad,
                p.precio,
                (p.cantidad * p.precio) as total_pagar, -- Calculamos el total al vuelo
                p.tipo_entrega,
                p.estado
            FROM pedidos p
            JOIN usuarios u ON p.usuario_id = u.id
            JOIN productos pr ON p.producto_id = pr.id
            ORDER BY p.fecha_pedido DESC
            """
            
            cursor.execute(query)
            pedidos = cursor.fetchall()

            if not pedidos:
                print("No hay pedidos registrados.")
            else:
                # Encabezado bonito
                print(f"{'ID':<3} | {'FECHA':<20} | {'CLIENTE':<15} | {'PRODUCTO':<18} | {'CANT':<4} | {'TOTAL':<8} | {'TIPO':<8}")
                print("-" * 100)
                
                for p in pedidos:
                    # p es una tupla: (id, fecha, cliente, producto, cant, precio, total, tipo, estado)
                    # p[6] es el total_pagar
                    print(f"{p[0]:<3} | {p[1]:<20} | {p[2]:<15} | {p[3]:<18} | {p[4]:<4} | ${p[6]:<7} | {p[7]:<8}")

    except sqlite3.Error as e:
        print(f"Error al leer la base de datos: {e}")

if __name__ == "__main__":
    ver_pedidos()