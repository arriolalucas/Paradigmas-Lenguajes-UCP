from collections import deque

def crear_cola():
    """Retorna un deque vacío para representar la cola"""
    return deque([])

def enqueue(cola, cliente):
    """
    Recibe la cola y el cliente a agregar.
    Agrega un cliente al final de la cola.
    """
    cola.append(cliente)

def dequeue(cola):
    """
    Recibe la cola.
    Retira y retorna el primer elemento del frente.
    """
    if len(cola) > 0:
        return cola.popleft()
    return None

def ver_proximo(cola_pref, cola_gen):
    """
    Recibe ambas colas.
    Retorna el próximo cliente sin retirarlo, priorizando preferencial.
    """
    if len(cola_pref) > 0:
        return cola_pref[0]
    if len(cola_gen) > 0:
        return cola_gen[0]
    return None

def atender_siguiente(cola_p, cola_g):
    """
    Recibe ambas colas.
    Atiende con prioridad preferencial.
    Retorna una tupla con el cliente atendido y su tipo (PREFERENCIAL/GENERAL)."""
    if len(cola_p) > 0:
        return dequeue(cola_p), "PREFERENCIAL"
    if len(cola_g) > 0:
        return dequeue(cola_g), "GENERAL"
    return None, None

def reporte_final(atendidos_p, atendidos_g, pendientes_p, pendientes_g):
    """
    Recibe las listas de clientes atendidos y pendientes.
    Muestra estadísticas finales y clientes sin atender.
    """
    total_atendidos = len(atendidos_p) + len(atendidos_g)
    print("\n" + "="*35)
    print("      REPORTE FINAL DE ATENCIÓN")
    print("="*35)
    print(f"Total clientes atendidos: {total_atendidos}")
    print(f"- Preferenciales: {len(atendidos_p)}") 
    print(f"- Generales: {len(atendidos_g)}") 
    
    total_pend = len(pendientes_p) + len(pendientes_g)
    if total_pend > 0:
        print(f"\nClientes sin atender: {total_pend}")
        print(f"- Preferenciales pendientes: {len(pendientes_p)}")
        print(f"- Generales pendientes: {len(pendientes_g)}")
    print("="*35)

def main():
    """
    Orquesta la ejecución del programa, llama a las funciones en orden.
    """
    c_preferencial = crear_cola()
    c_general = crear_cola()
    historial_p = []
    historial_g = []
    
    while True:
        print("\n=== SISTEMA DE ATENCIÓN BANCARIA ===")
        print("1. Registrar cliente")
        print("2. Atender siguiente")
        print("3. Ver estado de colas")
        print("4. Ver próximo")
        print("5. Atender todos")
        print("6. Salir")
        
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nombre = input("Nombre: ")
            while True:
                tipo = input("Tipo (P: Preferencial / G: General): ").upper()
                if tipo == "G" or tipo == "P":
                    break 
                print("Error: Tipo inválido.")
            tramite = input("Trámite: ")
            cliente = {"nombre": nombre, "tramite": tramite}
            
            if tipo == "P":
                enqueue(c_preferencial, cliente)
                print(f"Registrado en cola PREFERENCIAL.")
            else:
                enqueue(c_general, cliente)
                print(f"Registrado en cola GENERAL.")

        elif opcion == "2":
            cliente, tipo_at = atender_siguiente(c_preferencial, c_general)
            if cliente:
                print(f"ATENDIENDO A: {cliente['nombre']} | Tipo: {tipo_at} | Trámite: {cliente['tramite']}")
                if tipo_at == "PREFERENCIAL": 
                    historial_p.append(cliente)
                else: 
                    historial_g.append(cliente)
            else:
                print("No hay clientes en espera.")

        elif opcion == "3":
            print(f"Esperando -> Pref: {len(c_preferencial)} | Gral: {len(c_general)}")

        elif opcion == "4":
            prox = ver_proximo(c_preferencial, c_general)
            if prox:
                print(f"El próximo en ser atendido es: {prox['nombre']}")
            else:
                print("No hay nadie en la fila.")

        elif opcion == "5":
            print("Atendiendo a todos los pendientes...")
            while len(c_preferencial) > 0 or len(c_general) > 0:
                c, t = atender_siguiente(c_preferencial, c_general)
                if t == "PREFERENCIAL":
                    historial_p.append(c)
                else:
                    historial_g.append(c)
            print("Se han atendido todos los clientes.")

        elif opcion == "6":
            reporte_final(historial_p, historial_g, c_preferencial, c_general)
            break
        else:
            print("Opción inválida.")

if __name__ == "__main__":
    main()