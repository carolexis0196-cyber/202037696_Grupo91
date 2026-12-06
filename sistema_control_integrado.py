"""Sistema Integrado de Control Industrial y Automatización Modular.

Este módulo consolida la adquisición de datos mediante diccionarios, la
evaluación de límites de seguridad operativa y la ejecución del bucle
de control PID de la planta industrial.
"""

import time

ITERACIONES_BENCHMARK = 200_000


def crear_diccionario_planta(
    temperatura=88.5, velocidad=1150, presion=45.2, alarma=False
):
    """Crea e inicializa el diccionario de datos de la planta industrial."""
    return {
        "temperatura_planta": temperatura,
        "velocidad_motor_rpm": velocidad,
        "presion_caldera_psi": presion,
        "estado_alarma": alarma,
    }


def actualizar_diccionario(diccionario, temperatura, velocidad, presion):
    """Actualiza las variables de proceso y evalúa alertas de seguridad."""
    if temperatura > 85.0 or presion > 50.0:
        diccionario["estado_alarma"] = True
        print(
            "ALERTA: Se ha sobrepasado el límite "
            "operativo en la planta industrial."
        )
    else:
        diccionario["estado_alarma"] = False

    diccionario["temperatura_planta"] = temperatura
    diccionario["velocidad_motor_rpm"] = velocidad
    diccionario["presion_caldera_psi"] = presion
    return diccionario


def calcular_control_pid(
    valor_medido,
    setpoint,
    kp,
    ki,
    kd,
    error_acumulado,
    error_anterior,
):
    """Calcula la señal de control proporcional-integral-derivativa (PID)."""
    error = setpoint - valor_medido
    error_acumulado += error
    derivada = error - error_anterior

    salida_control = (kp * error) + (ki * error_acumulado) + (kd * derivada)

    if salida_control > 100.0:
        salida_control = 100.0
    elif salida_control < 0.0:
        salida_control = 0.0

    return salida_control, error_acumulado, error


def simular_bucle_pid(temperatura_inicial, setpoint, pasos):
    """Ejecuta el bucle PID y devuelve la temperatura y salida finales."""
    temperatura = temperatura_inicial
    error_acumulado = 0.0
    error_anterior = 0.0
    salida = 0.0

    for paso in range(1, pasos + 1):
        salida, error_acumulado, error_anterior = calcular_control_pid(
            temperatura, setpoint, 2.5, 0.1, 0.5,
            error_acumulado, error_anterior,
        )
        print(
            f"Paso {paso}: T = {temperatura:.1f} C "
            f"-> salida PID = {salida:.2f}%"
        )
        temperatura += 0.05 * salida

    return temperatura, salida


def medir_tiempo_cpu(iteraciones):
    """Mide el tiempo de CPU total y promedio del cálculo PID."""
    tiempo_inicio = time.process_time()

    for _ in range(iteraciones):
        calcular_control_pid(55.0, 70.0, 2.5, 0.1, 0.5, 0.0, 0.0)

    tiempo_total = time.process_time() - tiempo_inicio
    return tiempo_total, tiempo_total / iteraciones


def ejecutar_sistema_integrado():
    """Ejecuta el ciclo principal de monitoreo, control y medición de CPU."""
    # Fase 1: Inicialización de diccionarios de datos
    diccionario_datos = crear_diccionario_planta(
        temperatura=90.0, velocidad=1000, presion=52.0, alarma=False
    )

    # Fase 2: Actualización de variables y verificación de alertas
    diccionario_datos = actualizar_diccionario(
        diccionario_datos,
        diccionario_datos["temperatura_planta"],
        diccionario_datos["velocidad_motor_rpm"],
        diccionario_datos["presion_caldera_psi"],
    )

    # Fase 3: Bucle de control PID (planta por debajo del setpoint)
    simular_bucle_pid(temperatura_inicial=55.0, setpoint=70.0, pasos=5)

    # Fase 4: Medición de CPU sobre múltiples iteraciones
    tiempo_total, tiempo_promedio = medir_tiempo_cpu(ITERACIONES_BENCHMARK)

    print("Procesamiento del sistema integrado finalizado con éxito.")
    print(
        f"Tiempo de CPU ({ITERACIONES_BENCHMARK} iteraciones): "
        f"{tiempo_total:.6f} s"
    )
    print(f"Tiempo de CPU promedio por ciclo: {tiempo_promedio:.9f} s")


if __name__ == "__main__":
    ejecutar_sistema_integrado()
