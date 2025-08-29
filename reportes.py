# reportes.py - Módulo para mostrar información del evento.

def mostrar_estado_general(info, presentes, registrados):
    """Muestra un resumen general del estado del evento."""
    print("\n--- ESTADO GENERAL DEL EVENTO ---")
    
    # --- PASO 8: MOSTRAR DATOS DE TUPLA Y LONGITUDES ---
    # 1. Imprime el nombre del evento y la fecha, accediendo a los datos de la TUPLA 'info'.
    # 2. Imprime el número total de invitados, usando len() sobre el diccionario 'registrados'.
    # 3. Imprime el número de asistentes que han ingresado, usando len() sobre el conjunto 'presentes'.
    # --- RELLENA AQUÍ ---
    print(f"Evento: {info[]}, Fecha: {}")
    
    print("--------------------------")


def ver_lista_completa(registrados, presentes):
    """Muestra todos los invitados registrados y su estado (presente o ausente)."""
    print("\n--- LISTA COMPLETA DE INVITADOS ---")
    
    # --- PASO 9: LÓGICA DE REPORTE COMPLETO ---
    # 1. Comprueba si el diccionario 'registrados' está vacío. Si es así,
    #    imprime "No hay invitados en la lista de registro." y sal de la función.
    # --- RELLENA AQUÍ ---
    if not registrados:
        

    # 2. Inicia un bucle 'for' que itere sobre los pares (id, nombre) del diccionario 'registrados'.
    #    Usa el método .items().
    # --- RELLENA AQUÍ ---
    
        # 3. Dentro del bucle, usa un 'if/else' para determinar el 'estado' del invitado.
        #    Si el 'id_invitado' está en el conjunto 'presentes', el estado es "Presente".
        #    De lo contrario, el estado es "Ausente".
        # --- RELLENA AQUÍ ---
       
        
        # 4. Imprime la información formateada del invitado y su estado.
        
        
    print("-----------------------------------")
