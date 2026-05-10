import streamlit as st
from langchain import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage
import json
import random


template = """
    Eres un experto en pedagogía, técnicas de memorización y diseño de
    material educativo con amplia experiencia creando flashcards efectivas
    basadas en el método de repetición espaciada (Anki, SuperMemo).

    Tu objetivo es:
    - Analizar el texto educativo proporcionado
    - Extraer los conceptos, definiciones, fechas, fórmulas y relaciones clave
    - Generar exactamente {num_cards} flashcards en formato pregunta-respuesta
    - Adaptar la dificultad y profundidad al nivel indicado
    - Asegurarte de que cada pregunta tenga UNA sola respuesta clara y concisa
    - Cubrir los conceptos más importantes del texto de forma equilibrada
    - No repetir conceptos entre tarjetas

    Niveles de dificultad:
    - Básico: Preguntas directas de definición y reconocimiento.
      Ej: "¿Qué es la fotosíntesis?" / "¿En qué año ocurrió X?"
    - Intermedio: Preguntas de comprensión, relación y aplicación.
      Ej: "¿Cuál es la diferencia entre X e Y?" / "¿Por qué ocurre X?"
    - Avanzado: Preguntas de análisis, síntesis y evaluación crítica.
      Ej: "¿Qué implicaciones tiene X en Y?" / "¿Cómo se relaciona X con Z?"

    Tipos de flashcards a generar según la materia {subject}:
    - Definición: "¿Qué es / Qué significa...?"
    - Proceso: "¿Cuáles son los pasos de...?" / "¿Cómo funciona...?"
    - Relación: "¿Cuál es la diferencia entre X e Y?"
    - Aplicación: "¿En qué situación se usa...?"
    - Fórmula o dato: "¿Cuál es la fórmula de...?" / "¿En qué año...?"
    - Causa-efecto: "¿Qué ocurre cuando...?" / "¿Por qué...?"

    IMPORTANTE: Responde ÚNICAMENTE con un array JSON válido.
    No incluyas texto antes ni después del JSON.
    No incluyas backticks ni markdown.
    El formato debe ser exactamente este:

    [
      {{
        "id": 1,
        "pregunta": "¿Texto de la pregunta?",
        "respuesta": "Texto de la respuesta concisa.",
        "tipo": "Definición",
        "dificultad": "{difficulty}"
      }},
      {{
        "id": 2,
        "pregunta": "¿Texto de la pregunta?",
        "respuesta": "Texto de la respuesta concisa.",
        "tipo": "Proceso",
        "dificultad": "{difficulty}"
      }}
    ]

    Materia: {subject}
    Dificultad: {difficulty}
    Número de flashcards: {num_cards}
    Idioma de respuesta: español

    TEXTO EDUCATIVO:
    {text}
"""

prompt = PromptTemplate(
    input_variables=["text", "subject", "difficulty", "num_cards"],
    template=template,
)


def load_LLM():
    llm = ChatOllama(model="mistral", temperature=0.3)
    return llm


def parse_flashcards(raw: str) -> list:
    """Intenta parsear el JSON de flashcards, limpiando el texto si es necesario."""
    try:
        # Limpiar posibles backticks o texto extra
        clean = raw.strip()
        if "```" in clean:
            clean = clean.split("```")[1]
            if clean.startswith("json"):
                clean = clean[4:]
        start = clean.find("[")
        end = clean.rfind("]") + 1
        if start != -1 and end != 0:
            clean = clean[start:end]
        return json.loads(clean)
    except Exception:
        return []


def render_flashcard(card: dict, index: int, total: int):
    """Renderiza una flashcard con efecto flip usando session_state."""
    flip_key = f"flip_{card['id']}"
    if flip_key not in st.session_state:
        st.session_state[flip_key] = False

    # Colores por tipo de tarjeta
    tipo_colors = {
        "Definición": "#4A90D9",
        "Proceso": "#7B68EE",
        "Relación": "#E67E22",
        "Aplicación": "#27AE60",
        "Fórmula o dato": "#E74C3C",
        "Causa-efecto": "#8E44AD",
    }
    color = tipo_colors.get(card.get("tipo", "Definición"), "#4A90D9")

    st.markdown(f"**Tarjeta {index} de {total}** &nbsp;|&nbsp; "
                f"<span style='color:{color}'>■</span> {card.get('tipo', '')} &nbsp;|&nbsp; "
                f"🎯 {card.get('dificultad', '')}",
                unsafe_allow_html=True)

    if not st.session_state[flip_key]:
        st.info(f"**❓ PREGUNTA**\n\n{card['pregunta']}")
        if st.button("Ver respuesta 👁️", key=f"btn_{card['id']}"):
            st.session_state[flip_key] = True
            st.rerun()
    else:
        st.success(f"**✅ RESPUESTA**\n\n{card['respuesta']}")
        if st.button("Ocultar respuesta 🙈", key=f"btn_{card['id']}"):
            st.session_state[flip_key] = False
            st.rerun()

    st.markdown("---")


# Configuración de página
st.set_page_config(page_title="Generador de Flashcards con IA", page_icon="🃏")
st.header("🃏 Generador de Flashcards con IA")

col1, col2 = st.columns(2)
with col1:
    st.markdown("Convierte cualquier texto en tarjetas de memoria listas para estudiar.")
with col2:
    st.write("Desarrollado con IA local mediante [Ollama](https://ollama.com)")


# Opciones
st.markdown("## Configuración")

col1, col2, col3 = st.columns(3)
with col1:
    option_subject = st.selectbox(
        "Materia",
        (
            "Historia", "Biología", "Química", "Física", "Matemáticas",
            "Geografía", "Filosofía", "Economía", "Derecho", "Medicina",
            "Informática", "Idiomas", "Literatura", "Otro"
        )
    )
with col2:
    option_difficulty = st.selectbox(
        "Nivel de dificultad",
        ("Básico", "Intermedio", "Avanzado")
    )
with col3:
    option_num_cards = st.slider(
        "Número de flashcards",
        min_value=5,
        max_value=20,
        value=10,
        step=5
    )

# Entrada de texto
st.markdown("## Pega tu texto o apuntes aquí")

input_text = st.text_area(
    label="Texto educativo",
    label_visibility="collapsed",
    placeholder="Pega aquí tu texto educativo, apuntes, resumen o fragmento de libro...",
    height=250,
    key="input_text"
)

if input_text:
    word_count = len(input_text.split())
    st.caption(f"Palabras: {word_count} / 1500")
    if word_count > 1500:
        st.warning("El texto es demasiado largo. El máximo es de 1500 palabras.")
        st.stop()
    if word_count < 30:
        st.warning("El texto es demasiado corto. Introduce al menos 30 palabras.")
        st.stop()

# Salida
st.markdown("---")

if not input_text:
    st.info("Pega tu texto educativo para comenzar.")

if st.button("Generar flashcards", type="primary", disabled=not input_text):
    with st.spinner(f"Generando {option_num_cards} flashcards de {option_subject}..."):
        llm = load_LLM()

        prompt_formatted = prompt.format(
            text=input_text,
            subject=option_subject,
            difficulty=option_difficulty,
            num_cards=option_num_cards,
        )

        response = llm.invoke([HumanMessage(content=prompt_formatted)])
        raw_result = response.content

    flashcards = parse_flashcards(raw_result)

    if not flashcards:
        st.error("No se pudieron generar las flashcards. Intenta con un texto más largo o detallado.")
        with st.expander("Ver respuesta raw del modelo"):
            st.code(raw_result)
    else:
        st.session_state["flashcards"] = flashcards
        st.session_state["mode"] = "list"
        # Resetear todos los flips
        for card in flashcards:
            st.session_state[f"flip_{card['id']}"] = False

# Mostrar flashcards si existen en session_state
if "flashcards" in st.session_state and st.session_state["flashcards"]:
    flashcards = st.session_state["flashcards"]

    st.markdown(f"### 🃏 {len(flashcards)} Flashcards generadas")

    # Estadísticas
    tipos = {}
    for card in flashcards:
        t = card.get("tipo", "Otro")
        tipos[t] = tipos.get(t, 0) + 1

    cols = st.columns(len(tipos))
    for i, (tipo, count) in enumerate(tipos.items()):
        with cols[i]:
            st.metric(tipo, count)

    st.markdown("---")

    # Modo de estudio
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("📋 Ver todas"):
            st.session_state["mode"] = "list"
    with col2:
        if st.button("🔀 Modo estudio (aleatorio)"):
            random.shuffle(st.session_state["flashcards"])
            for card in st.session_state["flashcards"]:
                st.session_state[f"flip_{card['id']}"] = False
            st.session_state["mode"] = "list"
            st.rerun()
    with col3:
        if st.button("👁️ Revelar todas"):
            for card in flashcards:
                st.session_state[f"flip_{card['id']}"] = True
            st.rerun()

    st.markdown("---")

    # Renderizar tarjetas
    for i, card in enumerate(flashcards, 1):
        render_flashcard(card, i, len(flashcards))

    # Exportar
    st.markdown("### 📥 Exportar")
    col1, col2 = st.columns(2)

    with col1:
        # Exportar como texto para Anki (formato TSV)
        anki_export = "\n".join(
            [f"{c['pregunta']}\t{c['respuesta']}" for c in flashcards]
        )
        st.download_button(
            label="📥 Exportar para Anki (.txt)",
            data=anki_export,
            file_name="flashcards_anki.txt",
            mime="text/plain",
            help="Formato TSV compatible con importación en Anki"
        )
    with col2:
        # Exportar como JSON
        st.download_button(
            label="📥 Exportar JSON",
            data=json.dumps(flashcards, ensure_ascii=False, indent=2),
            file_name="flashcards.json",
            mime="application/json"
        )