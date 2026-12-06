"""Sistema Integrado de Control Industrial y Automatización Modular en Python.

Este módulo consolida la adquisición de datos mediante diccionarios, la
evaluación de límites de seguridad operativa y la ejecución del bucle
de control PID de la planta industrial. Cumple estrictamente con el
estándar internacional PEP 8.
"""

import sys
import time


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


def actualizar_diccionario(
    diccionario, temperatura, velocidad, presion
):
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

    salida_control = (
        (kp * error) + (ki * error_acumulado) + (kd * derivada)
    )

    if salida_control > 100.0:
        salida_control = 100.0
        print(
            "Saturación superior alcanzada en el "
            "actuador electrónico de la planta."
        )
    elif salida_control < 0.0:
        salida_control = 0.0

    return salida_control, error_acumulado, error


def ejecutar_sistema_integrado():
    """Ejecuta el ciclo principal de monitoreo, control y medición de CPU."""
    tiempo_inicio = time.process_time()

    # Fase 1: Inicialización de diccionarios de datos
    diccionario_datos = crear_diccionario_planta(
        temperatura=90.0,
        velocidad=1000,
        presion=52.0,
        alarma=False,
    )

    # Fase 2: Actualización de variables y verificación de alertas
    diccionario_datos = actualizar_diccionario(
        diccionario_datos,
        diccionario_datos["temperatura_planta"],
        diccionario_datos["velocidad_motor_rpm"],
        diccionario_datos["presion_caldera_psi"],
    )

    # Fase 3: Bucle de control PID
    salida_pid, error_acum, error_ant = calcular_control_pid(
        valor_medido=diccionario_datos["temperatura_planta"],
        setpoint=70.0,
        kp=2.5,
        ki=0.1,
        kd=0.5,
        error_acumulado=0.0,
        error_anterior=0.0,
    )

    tiempo_fin = time.process_time()
    tiempo_cpu = tiempo_fin - tiempo_inicio

    print("Procesamiento del sistema integrado finalizado con éxito.")
    print(f"Salida de Control PID calculada: {salida_pid:.2f}%")
    print(
        f"Marca de tiempo de CPU obtenida: "
        f"{tiempo_cpu:.6f} segundos."
    )


if __name__ == "__main__":
    ejecutar_sistema_integrado()
