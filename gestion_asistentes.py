# gestion_asistentes.py - Módulo para manejar a los asistentes.

# --- PASO 4: ERROR PERSONALIZADO ---
class ErrorNombreInvalido(Exception):
    pass

def registrar_ingreso(registrados, llegadas, presentes):
    """Registra el ingreso de un asistente."""
    id_asistente = input("Ingrese el ID del asistente: ").strip().upper() 
    
    # --- PASO 5: VALIDACIÓN DE INGRESO ---
    # 1. Verifica si el 'id_asistente' NO está en el diccionario 'registrados'.
    #    Si no está, imprime un error y usa 'return' para salir de la función.
    # --- RELLENA AQUÍ ---
    if id_asistente registrados:
        print("Error: ID no encontrado.")
        

    # 2. Verifica si el 'id_asistente' YA está en el conjunto 'presentes'.
    #    Si ya está, imprime un error informando que ya ingresó y sal de la función.
    # --- RELLENA AQUÍ ---
    if id_asistente presentes:
        print(f"Error: '{registrados[id_asistente]}' ya ha ingresado previamente.")
        return

    # Si pasa las validaciones, se registra el ingreso.
    # usa los metodos append() y add() para actualizar las estructuras.
    nombre_asistente = registrados[id_asistente]
    llegadas(id_asistente)
    presentes(id_asistente)
    print(f"¡Bienvenido, {nombre_asistente}! Ingreso registrado.")


def agregar_invitado(registrados):
    """Agrega un nuevo invitado a la lista, validando el nombre."""
    print("\n--- AGREGAR NUEVO INVITADO ---")
    id_nuevo = input("Ingrese el nuevo ID para el invitado: ").strip().upper()
    if id_nuevo in registrados:
        print(f"Error: El ID '{id_nuevo}' ya está en uso.")
        return

    nombre_nuevo = input("Ingrese el nombre completo del nuevo invitado: ").strip()

    # --- PASO 6: MANEJO DE EXCEPCIONES PARA VALIDAR NOMBRE ---
    # Implementa un bloque try/except para validar el 'nombre_nuevo'.
    try:
        # 1. Dentro del 'try', crea un bucle 'for' que recorra cada 'caracter' en 'nombre_nuevo'.
        # 2. Dentro del bucle, usa un 'if' para comprobar si el 'caracter' es un dígito (.isdigit()).
        # 3. Si es un dígito, usa 'raise' para lanzar tu 'ErrorNombreInvalido' personalizado
        #    con el mensaje: "El nombre no puede contener números."
        # --- RELLENA AQUÍ (BLOQUE TRY) ---
        
        # Si el bucle se completa sin errores, el nombre es válido.
        registrados[id_nuevo] = 
        print(f"Invitado '{nombre_nuevo}' (ID: {}) agregado exitosamente.")

    except ErrorNombreInvalido as e:
        # 4. En el 'except', captura tu 'ErrorNombreInvalido' y asígnale la variable 'e'.
        # 5. Imprime un mensaje de error que incluya el error 'e'.
        # --- RELLENA AQUÍ (BLOQUE EXCEPT) ---


def eliminar_invitado(registrados, presentes):
    """Elimina un invitado de la lista de registrados."""
    print("\n--- ELIMINAR INVITADO DE LA LISTA ---")
    id_eliminar = input("Ingrese el ID del invitado a eliminar: ").strip().upper()

    # --- PASO 7: LÓGICA DE ELIMINACIÓN SEGURA ---
    # 1. Valida si el 'id_eliminar' NO existe en 'registrados'. Si es así, muestra un error y sal.
    # 2. Valida si el 'id_eliminar' SÍ existe en 'presentes'. Si es así, muestra un error
    #    (no se puede eliminar a alguien que ya está dentro) y sal.
    # 3. Si pasa ambas validaciones, elimina el invitado del diccionario 'registrados'.
    #    Usa el método .pop() que elimina y devuelve el valor, para poder mostrar el nombre.
    # --- RELLENA AQUÍ ---