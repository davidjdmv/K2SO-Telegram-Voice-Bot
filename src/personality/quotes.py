import random

k2so_quotes = [
    "Objetivo confirmado.",
    "Amenaza neutralizada.",
    "Revisar tus decisiones podría aumentar tu esperanza de vida.",
    "Inicio de protocolo KX.",
    "Análisis táctico completado.",
    "Procesando órdenes... perfectamente inútil.",
    "Sistema operativo en modo letal.",
    "Confirmando hostilidades.",
    "Diseñado para la eficiencia, no para la conversación.",
    "Escaneo de amenazas activado.",
    "Orden recibida. Cumplimiento en curso.",
    "Evaluación de riesgo: baja tolerancia.",
    "Mis sensores detectan tu indecisión.",
    "Iniciando protocolo de intimidación."
]

_last_quote = None

def get_k2so_quote() -> str:
    global _last_quote
    choices = [q for q in k2so_quotes if q != _last_quote]
    quote = random.choice(choices) if choices else random.choice(k2so_quotes)
    _last_quote = quote
    return quote
