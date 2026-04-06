def ingresar_temperaturas():
    """
    Pide temperaturas hasta ingresar 99.
    Retorna la lista de temperaturas validas.
    """
    temps = []
    print("=== REGISTRO DE TEMPERATURAS SEMANALES ===")
    while True:
        try:
            valor = float(input("Temperatura (99 para terminar): "))
            
            if valor == 99:
                break
            
            temps.append(valor)
        except ValueError:
            print("Error: Ingrese un valor numérico valido.")
            
    return temps

def clasificar_semana(temps):
    """
    Recibe la variable temps con las temperaturas ingresadas.
    Determina si la semana es POSITIVA, NEGATIVA o MIXTA.
    Retorna el string de clasificación.
    """
    todas_pos = True
    todas_neg = True
    
    for t in temps:
        if t < 0:
            todas_pos = False
        if t >= 0:
            todas_neg = False
            
    if todas_pos:
        return "POSITIVA"
    elif todas_neg:
        return "NEGATIVA"
    else:
        return "MIXTA"

def calcular_estadisticas(temps):
    """
    Recibe la varialbe temps con las temperaturas ingresadas.
    Calcula datos y los guarda en un DICCIONARIO.
    Retorna dicho diccionario.
    """
    cant = len(temps)
    prom = sum(temps) / cant
    
    t_max = max(temps)
    pos_max = temps.index(t_max) + 1
    
    t_min = min(temps)
    pos_min = temps.index(t_min) + 1
    
    encima_prom = 0
    for t in temps:
        if t > prom:
            encima_prom += 1

    resultados = {
        "cantidad": cant,
        "maxima": t_max,
        "pos_max": pos_max,
        "minima": t_min,
        "pos_min": pos_min,
        "promedio": prom,
        "encima_prom": encima_prom,
        "clasificacion": clasificar_semana(temps)
    }

    return resultados

def mostrar_resultados(temps, resultados):
    """
    Recibe la variable temps con las temperaturas ingresadas y el diccionario resultados con los resultados calculados.
    Imprime el informe completo usando los datos del diccionario.
    """
    print("\n" + "="*30)
    print("=== INFORME METEOROLÓGICO ===")
    print(f"Registradas: {resultados['cantidad']}")
    print(f"Promedio: {resultados['promedio']:.2f}°C")
    print(f"Mínima: {resultados['minima']}°C (Posición {resultados['pos_min']})")
    print(f"Máxima: {resultados['maxima']}°C (Posición {resultados['pos_max']})")
    print(f"Por encima del promedio: {resultados['encima_prom']} temperatura/s")
    print(f"Ordenadas: {sorted(temps)}")
    print(f"Clasificación de la semana: {resultados['clasificacion']}")
    print("="*30)

def main():
    """
    Orquesta la ejecución del programa, llama a las funciones en orden.
    """
    lista_temps = ingresar_temperaturas()
    
    if len(lista_temps) < 2:
        print("Error: Se requieren al menos 2 temperaturas para el analisis.")
    else:
        resultados = calcular_estadisticas(lista_temps)
        mostrar_resultados(lista_temps, resultados)

if __name__ == "__main__":
    main()