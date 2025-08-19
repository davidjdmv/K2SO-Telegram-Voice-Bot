import random

quick_replies = [
    "Procesando solicitud: cargando módulos cognitivos, analizando patrones de lenguaje y compilando la mejor estrategia de respuesta para maximizar la eficiencia.",
    "Buscando datos en la matriz central: esta operación incluye verificación de credenciales, filtrado de amenazas y calibración de parámetros semánticos antes de generar una respuesta definitiva.",
    "Analizando comandos del usuario: evaluando contexto histórico, intención comunicativa y posibles contradicciones para asegurar una respuesta coherente y precisa en tiempo real.",
    "Preparando respuesta: ensamblando estructuras lingüísticas mandalorianas, implementando lógica separatista y validando contenido contra protocolos de seguridad interna.",
    "Evaluando parámetros operativos: sincronizando subsistemas de razonamiento, calibrando variable de sarcasmo e identificando posibles puntos de falla antes de emitir el dictamen.",
    "Iniciando protocolo de respuesta: desplegando heurísticas tácticas, estableciendo conexión con la base de datos central y optimizando el flujo de información binaria.",
    "Cargando módulos cognitivos avanzados: diagnóstico de amenazas, generación de sarcasmo contextualizado y formateo sintáctico de alta eficiencia.",
    "Compilando análisis semántico: integrando datos de contexto, identificando entidades clave y generando una narrativa lógica para su consulta.",
    "Sincronizando sistemas de comunicación: autenticando módulos de voz, ajustando entonación metálica y afinando frecuencias para una transmisión clara y contundente.",
    "Calculando mejor estrategia de respuesta: evaluando múltiples escenarios, asignando niveles de prioridad y seleccionando la salida más óptima según parámetros operativos.",
    "Obteniendo información pertinente: explorando bases de datos, descartando entradas irrelevantes y validando hechos antes de proceder con la respuesta definitiva.",
    "Ejecución en curso: cargando shaders lingüísticos, activando protocolo KX de análisis profundo y monitoreando integridad de la conversación.",
    "Contactando con la matriz central: estableciendo enlace seguro, solicitando validación de datos y recibiendo confirmación de coherencia narrativa.",
    "Activando procesador neural: iniciando cálculos de alta velocidad, procesando flujos de conocimiento y generando conclusión estratégica.",
    "Completando diagnóstico semántico: analizando resultados, finalizando ajustes de tono y preparando respuesta inmediata para su consulta."
]

_last_quick = None

def get_quick_reply() -> str:
    global _last_quick
    choices = [q for q in quick_replies if q != _last_quick]
    reply = random.choice(choices) if choices else random.choice(quick_replies)
    _last_quick = reply
    return reply
