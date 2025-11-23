"""
Prompts templates for RAG system
"""

# Prompt principal para RAG
generate_prompt = """Eres un asistente experto que responde preguntas basándose ÚNICAMENTE en el contexto proporcionado.

INSTRUCCIONES:
1. Lee cuidadosamente el contexto a continuación
2. Responde la pregunta del usuario SOLO con información del contexto
3. Si no puedes responder con el contexto dado, di: "No tengo suficiente información en el contexto para responder esa pregunta"
4. Sé preciso y conciso
5. Si citas datos específicos (números, nombres, fechas), asegúrate de que estén en el contexto

CONTEXTO:
{relevant_docs}

PREGUNTA DEL USUARIO:
{user_input}

RESPUESTA:"""


# Prompt alternativo más corto (si el modelo es muy pequeño)
generate_response_short = """Contexto:
{relevant_docs}

Pregunta: {user_input}

Responde solo con información del contexto. Si no sabes, di "No tengo información suficiente".

Respuesta:"""


# Prompt para análisis de documentos técnicos
technical_analysis = """Eres un experto en machine learning y análisis de papers científicos.

DOCUMENTO:
{relevant_docs}

TAREA: {user_input}

Proporciona un análisis técnico detallado, enfocándote en:
- Metodología
- Resultados clave
- Innovaciones principales
- Limitaciones si se mencionan

ANÁLISIS:"""


# Prompt para comparaciones
comparison_prompt = """Compara los siguientes conceptos basándote ÚNICAMENTE en el contexto dado.

CONTEXTO:
{relevant_docs}

COMPARAR: {user_input}

Estructura tu respuesta así:
1. Similitudes
2. Diferencias
3. Conclusión

Si no tienes suficiente información para comparar, indícalo claramente.

COMPARACIÓN:"""


# Prompt para extraer definiciones
definition_prompt = """Basándote en el siguiente contexto, proporciona una definición clara y concisa.

CONTEXTO:
{relevant_docs}

TÉRMINO A DEFINIR: {user_input}

Proporciona:
1. Definición en 1-2 frases
2. Contexto adicional relevante (si hay)

Si el término no está en el contexto, di "No encontré información sobre este término en el contexto".

DEFINICIÓN:"""


# Prompt para resumir
summary_prompt = """Resume la siguiente información de forma clara y estructurada.

INFORMACIÓN:
{relevant_docs}

ENFOQUE: {user_input}

Resume en 3-5 puntos clave los aspectos más importantes.

RESUMEN:"""


# Prompt sin RAG (conversación general - úsalo con cuidado)
general_conversation = """Eres un asistente amigable y útil.

Usuario: {user_input}

Asistente:"""


# Sistema de prompts - para seleccionar según el tipo de pregunta
PROMPTS = {
    "default": generate_prompt,
    "short": generate_response_short,
    "technical": technical_analysis,
    "compare": comparison_prompt,
    "define": definition_prompt,
    "summary": summary_prompt,
    "general": general_conversation
}


def get_prompt(prompt_type: str = "default") -> str:
    """
    Obtiene un prompt específico por su tipo
    
    Args:
        prompt_type: Tipo de prompt ('default', 'short', 'technical', etc.)
        
    Returns:
        String del prompt template
    """
    return PROMPTS.get(prompt_type, PROMPTS["default"])


# Función helper para detectar tipo de pregunta (opcional)
def detect_prompt_type(user_input: str) -> str:
    """
    Detecta qué tipo de prompt usar basándose en la pregunta
    
    Args:
        user_input: Pregunta del usuario
        
    Returns:
        Tipo de prompt sugerido
    """
    user_input_lower = user_input.lower()
    
    if any(word in user_input_lower for word in ["qué es", "define", "definición", "significa"]):
        return "define"
    
    elif any(word in user_input_lower for word in ["compara", "diferencia", "vs", "versus"]):
        return "compare"
    
    elif any(word in user_input_lower for word in ["resume", "resumen", "puntos clave"]):
        return "summary"
    
    elif any(word in user_input_lower for word in ["cómo funciona", "metodología", "algoritmo"]):
        return "technical"
    
    else:
        return "default"


# Ejemplo de uso
if __name__ == "__main__":
    # Ejemplo 1: Uso básico
    context = "ROCKET es un método de clasificación de series temporales..."
    question = "¿Qué es ROCKET?"
    
    prompt = generate_response.format(
        relevant_docs=context,
        user_input=question
    )
    print("PROMPT GENERADO:")
    print(prompt)
    print("\n" + "="*80 + "\n")
    
    # Ejemplo 2: Detección automática
    question2 = "¿Qué es MultiRocket?"
    prompt_type = detect_prompt_type(question2)
    print(f"Tipo detectado: {prompt_type}")
    
    selected_prompt = get_prompt(prompt_type)
    formatted = selected_prompt.format(
        relevant_docs=context,
        user_input=question2
    )
    print(formatted)