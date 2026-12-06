# ==============================================================================
# CONSULTA DINÁMICA DE REGISTROS BME680
# ==============================================================================

# Diccionario anidado corregido con mapa de memoria y nombres de registro
mapa_bme680 = {
    "0x60": {
        "nombre": "Configuración de Filtro",
        "status": True,
        "calib_val": 12,
        "limit": 100
    },
    "0x61": {
        "nombre": "Control de Gas",
        "status": True,
        "calib_val": 55,
        "limit": 200
    },
    "0x62": {
        "nombre": "Datos de Humedad",
        "status": False,
        "calib_val": 88,
        "limit": 90
    }
}

# Mapeo auxiliar (nombre en minúsculas -> dirección hexadecimal)
# Permite buscar tanto por '0x60' como por 'Configuración de Filtro'
nombre_a_dir = {
    datos["nombre"].lower(): direccion
    for direccion, datos in mapa_bme680.items()
}

# CONTROL NUMÉRICO: Límite máximo de iteraciones para prevenir ciclos infinitos
MAX_INTENTOS = 5
contador_intentos = 0

print("=" * 55)
print("   SISTEMA DE CONSULTA DE REGISTROS BME680 (I2C)   ")
print("=" * 55)
print("• Ingrese una dirección (ej. 0x60) o nombre del registro.")
print("• Escriba 'salir' para finalizar la sesión.\n")

# Ciclo de búsqueda con control numérico estricto
while contador_intentos < MAX_INTENTOS:
    contador_intentos += 1
    intentos_restantes = MAX_INTENTOS - contador_intentos
    
    # Solicitud de entrada al usuario
    entrada = input(f"[{contador_intentos}/{MAX_INTENTOS}] Consulta: ").strip()

    # Opción de salida voluntaria
    if entrada.lower() == "salir":
        print("\n[INFO] Sesión finalizada por el usuario.")
        break

    # Normalización del parámetro de búsqueda
    entrada_normalizada = entrada.lower()
    direccion_destino = None

    if entrada_normalizada in mapa_bme680:
        direccion_destino = entrada_normalizada
    elif entrada_normalizada in nombre_a_dir:
        direccion_destino = nombre_a_dir[entrada_normalizada]

    # BÚSQUEDA SEGURA MEDIANTE EL MÉTODO .get()
    # Si la clave no existe, retorna None sin romper el programa con un KeyError
    especificaciones = mapa_bme680.get(direccion_destino)

    if especificaciones:
        print(f"\n✅ REGISTRO ENCONTRADO [{direccion_destino.upper()}]")
        print("-" * 40)
        for clave, valor in especificaciones.items():
            print(f"  • {clave.upper():<10} : {valor}")
        print("-" * 40 + "\n")
    else:
        print(f"❌ Error: El registro o dirección '{entrada}' no existe.")
        print(f"   Intentos restantes en esta sesión: {intentos_restantes}\n")

# Control de finalización por desbordamiento de intentos
if contador_intentos >= MAX_INTENTOS and entrada.lower() != "salir":
    print(f"⛔ LÍMITE ALCANZADO: Se han agotado los {MAX_INTENTOS} intentos permitidos.")
    print("   El programa se cierra para proteger los recursos del sistema.")
