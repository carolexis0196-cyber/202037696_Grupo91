"""Sistema Integrado de Control Industrial y Monitoreo de Sensores.

Consolida los módulos de control de procesos (Tarea 2), mapas de registros
de hardware (Tarea 3) y algoritmos optimizados de procesamiento (Tarea 4)
desarrollados por el Grupo 91 bajo el estándar PEP 8.
"""

import time

ITERACIONES_CPU = 100_000

# --- MÓDULO TAREA 3: MAPA DE REGISTROS (SENSOR MPU6050) ---
REGISTRO_MPU = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000,
    },
    "0x3D": {
        "register_name": "ACCEL_YOUT_L",
        "bit_mask": 0xE0,
        "sampling_rate": 1000,
    },
    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0x40,
        "sampling_rate": 100,
    },
}


def consultar_registro(clave_busqueda):
    """Consulta de forma segura un registro por direccion o nombre."""
    registro = REGISTRO_MPU.get(clave_busqueda)
    if registro:
        return registro
    for datos in REGISTRO_MPU.values():
        if datos.get("register_name") == clave_busqueda:
            return datos
    return None


# --- MÓDULO TAREA 2: LÓGICA DE CONTROL (BOMBEO Y DESTILADORA) ---
def controlar_bombeo_tanque(nivel_inicial, ciclos=5):
    """Evalua el nivel del tanque hidroelectrico (Escenario 3)."""
    nivel = nivel_inicial
    for _ in range(ciclos):
        if nivel <= 0 or nivel >= 100:
            print("ERROR: Falla de lectura del sensor de nivel.")
            break
        if nivel < 15:
            nivel += 5
        elif nivel <= 85:
            nivel += 2
        else:
            nivel -= 4
    return nivel


def controlar_flujo_destiladora(caudal_inicial, ciclos=5):
    """Regula el caudal de bioetanol en L/min (Escenario 4)."""
    caudal = caudal_inicial
    for _ in range(ciclos):
        if caudal > 25:
            print("VALIDACION: Lote descartado por turbulencia.")
            break
        if caudal < 12:
            caudal += 1.5
        elif caudal <= 18:
            caudal += 0.1
        else:
            caudal -= 2.0
    return round(caudal, 2)


# --- MÓDULO TAREA 4: PROCESAMIENTO OPTIMIZADO (PRESIÓN Y SERVOS) ---
def verificar_presion_opt(historico, lectura_actual):
    """Actualiza el historico sin duplicar memoria RAM (Escenario 3)."""
    historico.append(lectura_actual)
    return lectura_actual > 5.0


def procesar_angulos_servo_opt(angulos):
    """Convierte angulos flotantes a enteros de forma directa (Escenario 5)."""
    return [int(angulo) for angulo in angulos]


def ejecutar_benchmark_cpu():
    """Mide el tiempo de CPU del sistema integrado."""
    historico_presion = [1.2, 3.4, 5.6, 2.1, 4.5]
    angulos_robot = [45.5, 90.2, 12.3, 179.9]

    inicio = time.process_time()
    for _ in range(ITERACIONES_CPU):
        consultar_registro("0x3B")
        verificar_presion_opt(historico_presion, 4.8)
        procesar_angulos_servo_opt(angulos_robot)
    tiempo_total = time.process_time() - inicio
    return tiempo_total, tiempo_total / ITERACIONES_CPU


def main():
    """Ejecuta la integracion completa de los modulos del grupo."""
    reg = consultar_registro("0x3B")
    nivel_final = controlar_bombeo_tanque(nivel_inicial=12)
    caudal_final = controlar_flujo_destiladora(caudal_inicial=11.0)
    t_total, t_ciclo = ejecutar_benchmark_cpu()

    print(f"Registro activo MPU6050: {reg['register_name']}")
    print(f"Nivel final tanque: {nivel_final}% | Caudal: {caudal_final} L/min")
    print(f"Tiempo CPU ({ITERACIONES_CPU} ciclos): {t_total:.6f} s")
    print(f"Tiempo promedio por ejecucion: {t_ciclo:.9f} s")


if __name__ == "__main__":
    main()
