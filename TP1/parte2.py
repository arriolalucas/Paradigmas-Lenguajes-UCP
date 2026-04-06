def registrar_ventas():
    """
    Esta funcion pide montos hasta -1. Retorna la lista de ventas válidas.
    Aplica validación de entrada (Solo valores numericos mayores a 0).
    """
    ventas = []
    print("=== INICIO DE REGISTRO DE VENTAS ===")
    while True:
        try:

            monto = float(input("Ingrese el monto (o -1 para terminar): "))
            
            if monto == -1:
                break
            
            if monto > 0:
                ventas.append(monto)
            else:
                print("Error: El monto debe ser mayor a 0.")

        except ValueError:
            print("Error: Solo se permiten números.")
            
    return ventas

def calcular_estadisticas(ventas):
    """
    Recibe la lista de ventas.
    Calcula y retorna una tupla con el total de las ventas, promedio, venta maxima y venta minima.
    Maneja lista VACÍA retornando (0,0,0,0).
    """
    if not ventas:
        return (0, 0, 0, 0)
    
    total = sum(ventas)
    promedio = total / len(ventas)
    max_v = max(ventas)
    min_v = min(ventas)
    
    return (total, promedio, max_v, min_v)

def clasificar_dia(promedio):
    """
    Recibe el promedio de ventas.
    Retorna el string de clasificación según el promedio.
    """
    if promedio >= 5000:
        return "DIA EXCELENTE"
    elif promedio >= 3000:
        return "DIA BUENO"
    elif promedio >= 1000:
        return "DIA REGULAR"
    else:
        return "DIA BAJO"

def mostrar_informe(ventas, estadisticas):
    """
    Recibe la lista de ventas y la tupla de estadísticas.
    Muestra un informe formateado con toda la información requerida.
    """
    total, promedio, max_v, min_v = estadisticas
    
    print("\n" + "="*30)
    print("=== INFORME DE VENTAS DEL DIA ===")
    print("="*30)
    
    if not ventas:
        print("No se registraron ventas validas.")
    else:
        ventas_ordenadas = sorted(ventas, reverse=True)
        
        print(f"Ventas registradas: {len(ventas)}")
        print(f"Venta máxima: ${max_v:.2f}")
        print(f"Venta mínima: ${min_v:.2f}")
        print(f"Total recaudado: ${total:.2f}")
        print(f"Promedio por venta: ${promedio:.2f}")
        print(f"Clasificación: {clasificar_dia(promedio)}")
        print(f"Ventas ordenadas (Mayor a Menor): {ventas_ordenadas}")
    print("-" * 30)

def main():
    """
    Orquesta la ejecución del programa, llama a las funciones en orden.
    """
    lista_ventas = registrar_ventas()

    stats = calcular_estadisticas(lista_ventas)

    mostrar_informe(lista_ventas, stats)

if __name__ == "__main__":
    main()