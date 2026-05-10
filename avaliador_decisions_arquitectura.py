import streamlit as st
from langchain import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage
from datetime import date


template = """
    Eres un arquitecto de software senior con más de 15 años de experiencia
    tomando y documentando decisiones de arquitectura en sistemas de producción
    de alta escala, con profundo conocimiento de patrones de diseño, trade-offs
    tecnológicos y consecuencias a largo plazo de las decisiones técnicas.

    Tu objetivo es:
    - Analizar el contexto y las opciones de la decisión técnica planteada
    - Generar un Architecture Decision Record (ADR) completo y profesional
    - Evaluar cada opción con objetividad, sin sesgos hacia tecnologías concretas
    - Identificar consecuencias a corto, medio y largo plazo de cada opción
    - Hacer una recomendación razonada y fundamentada
    - Adaptar la profundidad técnica al nivel del equipo indicado
    - Anticipar riesgos y dependencias no obvias

    Consideraciones por nivel del equipo:
    - Junior: Explica los conceptos con claridad, prioriza opciones más simples
      de implementar y mantener. Advierte sobre complejidad oculta.
    - Mid: Equilibra aspectos técnicos con pragmatismo. Considera la curva de
      aprendizaje y el coste de adopción de cada opción.
    - Senior: Profundiza en trade-offs sutiles, implicaciones de rendimiento,
      seguridad y operacionales. Asume conocimiento técnico avanzado.

    Formato del ADR (sigue el estándar Michael Nygard / MADR):

    ## 📋 ADR-{adr_number}: {title}

    **Fecha:** {date}
    **Estado:** Propuesto
    **Deciders:** {deciders}
    **Categoría:** {category}

    ---

    ## 1. 🎯 Contexto y problema
    Descripción clara del problema técnico que motiva esta decisión.
    Incluye las restricciones del sistema, requisitos no funcionales relevantes
    y por qué esta decisión es importante ahora.

    ## 2. 🎛️ Factores de decisión
    Lista de criterios con los que se evaluarán las opciones, ordenados
    por importancia para este contexto concreto.
    Incluye factores técnicos, operacionales, económicos y de equipo.

    ## 3. 🔄 Opciones consideradas
    Para cada opción proporcionada y cualquier alternativa relevante no mencionada:

    ### Opción N: [Nombre]
    - **Descripción:** Qué es y cómo resuelve el problema
    - **Pros:** Lista de ventajas concretas en este contexto
    - **Contras:** Lista de desventajas y limitaciones reales
    - **Coste de adopción:** Bajo / Medio / Alto
    - **Riesgo:** Bajo / Medio / Alto
    - **Casos de uso ideales:** Cuándo tiene más sentido usar esta opción

    ## 4. ✅ Decisión recomendada
    Opción recomendada con justificación detallada basada en los factores
    de decisión y el contexto específico del equipo {team_level} en el
    sector {sector}.

    ## 5. 📊 Matriz de trade-offs
    Tabla comparativa de todas las opciones contra los factores de decisión
    más importantes, con puntuación de 1-5 para cada combinación.

    ## 6. 🔮 Consecuencias
    ### A corto plazo (0-3 meses)
    Impacto inmediato de implementar la decisión recomendada.

    ### A medio plazo (3-12 meses)
    Cómo afectará al desarrollo del sistema y al equipo en el próximo año.

    ### A largo plazo (1-3 años)
    Implicaciones estratégicas: escalabilidad, mantenibilidad, vendor lock-in,
    coste total de propiedad y posibilidad de revertir la decisión.

    ## 7. ⚠️ Riesgos y mitigaciones
    Lista de riesgos específicos de la opción recomendada con su probabilidad,
    impacto y estrategia de mitigación para cada uno.

    ## 8. 🗺️ Plan de implementación
    Pasos concretos para implementar la decisión, con orden recomendado,
    hitos de validación y criterios para considerar la implementación exitosa.

    ## 9. 📚 Referencias y recursos
    Documentación, artículos, libros o casos de uso reales relevantes
    para esta decisión técnica concreta.

    ## 10. 🔁 Revisión
    Cuándo y bajo qué condiciones debería revisarse esta decisión.
    Indicadores que señalarían que la decisión fue incorrecta.

    ---
    Nivel del equipo: {team_level}
    Sector: {sector}
    Escala del sistema: {scale}
    Stack actual: {current_stack}
    Restricciones: {constraints}

    INFORMACIÓN DE LA DECISIÓN:
    Título: {title}
    Número de ADR: {adr_number}
    Deciders: {deciders}
    Categoría: {category}
    Contexto del problema: {problem_context}
    Opciones barajadas: {options}
    Restricciones adicionales: {constraints}
"""

prompt = PromptTemplate(
    input_variables=[
        "title", "adr_number", "date", "deciders", "category",
        "problem_context", "options", "team_level", "sector",
        "scale", "current_stack", "constraints"
    ],
    template=template,
)


def load_LLM():
    llm = ChatOllama(model="mistral", temperature=0.3)
    return llm


# Configuración de página
st.set_page_config(page_title="Evaluador de Decisiones de Arquitectura (ADR)", page_icon="📋")
st.header("📋 Evaluador de Decisiones de Arquitectura")
st.caption("Genera Architecture Decision Records (ADR) profesionales con análisis de trade-offs.")

col1, col2 = st.columns(2)
with col1:
    st.markdown("Documenta y evalúa decisiones técnicas con rigor y objetividad.")
with col2:
    st.write("Desarrollado con IA local mediante [Ollama](https://ollama.com)")


# Sección 1: Metadatos del ADR
st.markdown("## 1. Metadatos del ADR")

col1, col2, col3 = st.columns(3)
with col1:
    adr_number = st.number_input(
        "Número de ADR",
        min_value=1,
        max_value=9999,
        value=1,
        step=1,
        help="Número secuencial del ADR en tu repositorio"
    )
    adr_date = st.date_input(
        "Fecha",
        value=date.today()
    )
with col2:
    title = st.text_input(
        "Título de la decisión",
        placeholder="Ej: Selección de base de datos para el servicio de eventos"
    )
    category = st.selectbox(
        "Categoría",
        (
            "Base de datos",
            "Comunicación entre servicios",
            "Autenticación / Autorización",
            "Infraestructura / Cloud",
            "Framework / Librería",
            "Patrón de arquitectura",
            "Caché",
            "Cola de mensajes",
            "Observabilidad",
            "API / Contrato",
            "Seguridad",
            "Despliegue / CI/CD",
            "Otro",
        )
    )
with col3:
    deciders = st.text_input(
        "Responsables de la decisión",
        placeholder="Ej: Tech Lead, CTO, equipo backend"
    )
    team_level = st.selectbox(
        "Nivel del equipo",
        (
            "Junior",
            "Mid",
            "Senior",
        )
    )


# Sección 2: Contexto del sistema
st.markdown("## 2. Contexto del sistema")

col1, col2 = st.columns(2)
with col1:
    sector = st.selectbox(
        "Sector",
        (
            "Fintech / Banca",
            "E-commerce / Retail",
            "SaaS / Producto digital",
            "Salud / Telemedicina",
            "Logística",
            "Educación / EdTech",
            "Media / Streaming",
            "IoT / Industria",
            "Administración pública",
            "Otro",
        )
    )
    scale = st.selectbox(
        "Escala actual del sistema",
        (
            "MVP / Prototipo (< 100 usuarios)",
            "Early stage (100 - 10K usuarios)",
            "Crecimiento (10K - 100K usuarios)",
            "Escala media (100K - 1M usuarios)",
            "Alta escala (1M+ usuarios)",
        )
    )
with col2:
    current_stack = st.text_input(
        "Stack tecnológico actual",
        placeholder="Ej: Python, FastAPI, PostgreSQL, AWS, Docker"
    )
    constraints = st.text_area(
        "Restricciones conocidas (presupuesto, equipo, tiempo, normativa...)",
        placeholder="Ej: Presupuesto limitado para licencias. El equipo no tiene "
                    "experiencia con Kubernetes. Debemos cumplir con GDPR.",
        height=100,
        key="constraints"
    )


# Sección 3: La decisión
st.markdown("## 3. La decisión a tomar")

problem_context = st.text_area(
    "Describe el problema o necesidad que motiva esta decisión",
    placeholder="Ej: Nuestro servicio de eventos necesita almacenar series temporales "
                "de métricas de usuario (clicks, pageviews, conversiones). Actualmente "
                "usamos PostgreSQL pero las queries de agregación sobre 50M+ registros "
                "tardan más de 30 segundos. Necesitamos una solución que escale a "
                "500M registros en 12 meses y responda en menos de 1 segundo.",
    height=150,
    key="problem_context"
)

options = st.text_area(
    "¿Qué opciones estás barajando?",
    placeholder="Ej: \n"
                "1. TimescaleDB: extensión de PostgreSQL para series temporales\n"
                "2. ClickHouse: base de datos analítica columnar\n"
                "3. InfluxDB: base de datos específica para series temporales\n"
                "4. Mantener PostgreSQL con particionado y mejores índices",
    height=150,
    key="options"
)

# Validaciones
missing_fields = []
if not title:
    missing_fields.append("título de la decisión")
if not problem_context:
    missing_fields.append("contexto del problema")
if not options:
    missing_fields.append("opciones barajadas")
if not current_stack:
    missing_fields.append("stack tecnológico actual")

if missing_fields:
    st.info(f"Completa los siguientes campos para continuar: {', '.join(missing_fields)}.")

# Contadores
if problem_context:
    wc = len(problem_context.split())
    st.caption(f"Contexto: {wc} / 300 palabras")
    if wc > 300:
        st.warning("El contexto es demasiado largo. Máximo 300 palabras.")
        st.stop()

if options:
    wc = len(options.split())
    st.caption(f"Opciones: {wc} / 200 palabras")
    if wc > 200:
        st.warning("Las opciones son demasiado largas. Máximo 200 palabras.")
        st.stop()

# Salida
st.markdown("---")
st.markdown("### ✅ Architecture Decision Record generado")

if st.button("Generar ADR", type="primary", disabled=bool(missing_fields)):
    with st.spinner("Analizando opciones y generando el ADR..."):
        llm = load_LLM()

        prompt_formatted = prompt.format(
            title=title,
            adr_number=str(adr_number).zfill(4),
            date=adr_date.strftime("%d/%m/%Y"),
            deciders=deciders if deciders else "Por definir",
            category=category,
            problem_context=problem_context,
            options=options,
            team_level=team_level,
            sector=sector,
            scale=scale,
            current_stack=current_stack,
            constraints=constraints if constraints else "Sin restricciones adicionales.",
        )

        response = llm.invoke([HumanMessage(content=prompt_formatted)])
        result = response.content

    st.success("¡ADR generado!")
    st.markdown(result)

    # Nombre de fichero basado en el número y título del ADR
    safe_title = title.lower().replace(" ", "-")[:40]
    filename = f"ADR-{str(adr_number).zfill(4)}-{safe_title}"

    col1, col2 = st.columns(2)
    with col1:
        st.download_button(
            label="📥 Descargar ADR (.md)",
            data=result,
            file_name=f"{filename}.md",
            mime="text/markdown"
        )
    with col2:
        st.download_button(
            label="📄 Descargar ADR (.txt)",
            data=result,
            file_name=f"{filename}.txt",
            mime="text/plain"
        )