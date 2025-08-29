# main.py - Programa Principal

# --- PASO 1: IMPORTACIÓN DE MÓDULOS ---
# Importa los dos módulos necesarios para que el programa funcione:
# 'gestion_asistentes' y 'reportes'.
# --- RELLENA AQUÍ ---



# --- ESTRUCTURAS DE DATOS ---
# (No necesitas modificar esto)
asistentes_registrados = {"ID001": "Juan Perez", "ID002": "Ana Garcia", "ID003": "Luis Fernandez"}
orden_de_llegada = []
asistentes_presentes = set()
info_evento = ("Conferencia de Python", "29/08/2025", "Auditorio Principal")

def main():
    """Función principal con el menú del programa."""
    while True:
        print("\n--- Menú del Evento ---")
        print("1. Registrar Ingreso de Asistente")
        print("2. Mostrar Estado General del Evento")
        print("3. Ver Lista Completa de Invitados (y su estado)")
        print("--- Gestión de Invitados ---")
        print("4. Agregar Nuevo Invitado a la Lista")
        print("5. Eliminar Invitado de la Lista")
        print("6. Salir")
        opcion = input("Selecciona una opción: ")

        # --- PASO 2: LÓGICA DEL MENÚ ---
        # Completa el bloque 'if/elif/else' para llamar a las funciones correctas
        # de los módulos importados según la 'opcion' del usuario.
        if opcion == '1':
            # Llama a la función para registrar un ingreso.
            # Pásale las 3 estructuras de datos que modifica: registrados, llegadas y presentes.
            # --- RELLENA AQUÍ ---

        opcion == '2':
            # Llama a la función que muestra el estado general.
            # Pásale las estructuras que necesita para leer la información.
            # --- RELLENA AQUÍ ---
            reportes.mostrar_estado_general()

        elif opcion == '3':
            # Llama a la función que muestra la lista completa de invitados.
            # --- RELLENA AQUÍ ---

        elif opcion == '4':
            # Llama a la función para agregar un invitado.
            # --- RELLENA AQUÍ ---
            gestion_asistentes(asistentes_registrados)

        elif opcion == '':
            # Llama a la función para eliminar un invitado.
            # --- RELLENA AQUÍ ---

        elif opcion == '6':
            print("Cerrando el sistema de registro. ¡Gracias!")
            # --- RELLENA AQUÍ ---
            # Añade la palabra clave para romper el bucle 'while' y terminar el programa.
        else:
            # --- RELLENA AQUÍ ---
            # Muestra un mensaje de error para opciones no válidas.
            print()


# --- PASO 3: PUNTO DE ENTRADA ---
# Asegúrate de que la función 'main()' solo se ejecute cuando este archivo
# es el programa principal.
# --- RELLENA AQUÍ ---
