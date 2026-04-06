def crear_historial():
    """Retorna una lista vacía que funcionará como pila."""
    return []

def push(pila, url):
    """
    Recibe la pila y una URL.
    Agrega la URL al tope de la pila.
    """
    pila.append(url)

def esta_vacia(pila):
    """Retorna True si la pila no tiene elementos."""
    return len(pila) == 0

def pop(pila):
    """
    Recibe la pila.
    Elimina y retorna el elemento del tope.
    """
    if not esta_vacia(pila):
        return pila.pop()
    return None

def peek(pila):
    """
    Recibe la pila.
    Retorna el tope sin eliminarlo.
    """
    if not esta_vacia(pila):
        return pila[-1]
    return None

def url_valida(pila, url):
    """
    Recibe pila y url.
    Valida que la URL no sea vacía y que no sea 
    igual a la actual (tope).
    """
    if url.strip() == "":
        print("Error: La URL no puede estar vacía.")
        return False
    
    if not esta_vacia(pila) and peek(pila) == url:
        print(f"Error: Ya estás en {url}. No se puede repetir consecutivamente.")
        return False
        
    return True

def mostrar_historial(pila):
    """
    Recibe la pila.
    Muestra el historial de más reciente a más antiguo.
    """
    if esta_vacia(pila):
        print("El historial está vacío.")
    else:
        print("\n=== Historial (Reciente -> Antiguo) ===")

        for i in range(len(pila) - 1, -1, -1):
            if i == len(pila) - 1:
                print(f"[tope] {pila[i]}")
            else:
                print(f"       {pila[i]}")
        print("---------------------------------------")

def main():
    """
    Orquesta la ejecución del programa, llama a las funciones en orden.
    """
    navegacion = crear_historial()
    
    while True:
        print("\n=== HISTORIAL DE NAVEGACIÓN ===")
        print("1. Visitar página")
        print("2. Atrás")
        print("3. Página actual")
        print("4. Ver historial")
        print("5. Limpiar")
        print("6. Salir")
        
        opcion = input("Elija una opción: ")

        if opcion == "1":
            nueva_url = input("Ingrese la URL: ")
            if url_valida(navegacion, nueva_url):
                push(navegacion, nueva_url)
                print(f"Visitando: {nueva_url}")

        elif opcion == "2":
            if esta_vacia(navegacion):
                print("\n Error: No hay páginas anteriores.")
            else:
                borrada = pop(navegacion)
                print(f"Saliendo de: {borrada}")
                actual = peek(navegacion)
                if actual:
                    print(f"Ahora estás en: {actual}")
                else:
                    print("\n Historial vacío.")

        elif opcion == "3":
            actual = peek(navegacion)
            if actual:
                print(f"Página actual: {actual}")
            else:
                print("\n No hay ninguna página abierta.")

        elif opcion == "4":
            mostrar_historial(navegacion)

        elif opcion == "5":
            if esta_vacia(navegacion):
                print("\n >>El historial ya está vacio.")
            else:
                while not esta_vacia(navegacion):
                    pop(navegacion)
                print("\n Historial limpio.")

        elif opcion == "6":
            print("\n Cerrando navegador...")
            break
        else:
            print("\n Opción inválida.")

if __name__ == "__main__":
    main()