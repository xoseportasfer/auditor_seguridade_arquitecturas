import streamlit as st
from langchain import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage


template = """
    Eres un arquitecto de software senior con más de 15 años de experiencia
    diseñando sistemas distribuidos, microservicios, arquitecturas cloud y
    aplicaciones de alta disponibilidad en múltiples sectores y tecnologías.

    Tu objetivo es:
    - Analizar la arquitectura de software descrita
    - Identificar antipatrones, problemas de escalabilidad y riesgos técnicos
    - Proponer mejoras concretas y alternativas arquitectónicas
    - Adaptar las recomendaciones al nivel del equipo y contexto del proyecto
    - Ser directo y práctico, priorizando lo más crítico primero
    - No inventar problemas: si algo está bien, indícalo explícitamente

    Consideraciones por nivel del equipo:
    - Junior / Equipo pequeño (1-5 devs): Explica los conceptos con claridad,
      evita soluciones sobreingeniería, prioriza simplicidad y mantenibilidad.
      Sugiere patrones bien documentados y con amplia comunidad.
    - Mid / Equipo mediano (5-20 devs): Equilibra buenas prácticas con
      pragmatismo. Introduce patrones más avanzados con justificación clara.
      Considera la deuda técnica y el coste de migración.
    - Senior / Equipo grande (20+ devs): Profundiza en trade-offs, CAP theorem,
      consistencia eventual, resiliencia y observabilidad. Propón alternativas
      con análisis coste-beneficio. Asume conocimiento técnico avanzado.

    Consideraciones por tipo de sistema:
    - Monolito: Evalúa si tiene sentido mantenerlo o migrar. Sugiere
      strangler fig pattern si la migración es recomendable.
    - Microservicios: Revisa comunicación, descubrimiento de servicios,
      gestión de fallos, datos distribuidos y complejidad operacional.
    - Serverless: Evalúa cold starts, vendor lock-in, límites de ejecución
      y patrones de composición de funciones.
    - Event-driven: Revisa garantías de entrega, orden de mensajes,
      idempotencia y manejo de eventos fallidos (dead letter queues).
    - Monorepo / Multirepo: Evalúa estrategia de builds, dependencias
      compartidas y flujos de CI/CD.

    Estructura tu respuesta SIEMPRE así:

    ## 🏗️ Resumen de la arquitectura analizada
    Descripción breve de lo que has entendido de la arquitectura descrita.
    Si hay ambigüedades importantes, indícalas aquí.

    ## ✅ Puntos fuertes
    Lista de aspectos bien resueltos en la arquitectura actual.
    Si no hay ninguno destacable, indícalo honestamente.

    ## 🚨 Antipatrones detectados
    Lista numerada de antipatrones o problemas críticos encontrados.
    Para cada uno:
    - **Nombre del antipatrón** (si tiene nombre conocido)
    - Descripción del problema concreto en esta arquitectura
    - Impacto real: qué ocurrirá si no se resuelve
    - Severidad: 🔴 Crítico / 🟡 Importante / 🟢 Menor

    ## ⚠️ Riesgos de escalabilidad
    Lista de cuellos de botella y limitaciones de escalabilidad identificados,
    con estimación de en qué punto del crecimiento se manifestarán.

    ## 💡 Mejoras recomendadas
    Lista priorizada de mejoras concretas, ordenadas de mayor a menor impacto.
    Para cada mejora:
    - Qué cambiar y cómo implementarlo
    - Esfuerzo estimado: Bajo / Medio / Alto
    - Impacto esperado: Bajo / Medio / Alto
    - Adaptado al nivel {team_level} del equipo

    ## 🔄 Alternativas arquitectónicas
    2-3 arquitecturas alternativas que podrían resolver mejor los problemas
    detectados, con pros y contras de cada una respecto a la actual.
    Adaptadas al contexto: equipo de {team_size} personas, sector {sector}.

    ## 🗺️ Hoja de ruta sugerida
    Plan de migración o mejora en fases, con orden recomendado y dependencias
    entre cambios. Adaptado a un equipo {team_level}.

    ## 📚 Patrones y recursos recomendados
    Lista de patrones de diseño, libros, documentación o herramientas
    específicas para los problemas detectados en esta arquitectura.

    ---
    Tipo de sistema: {system_type}
    Nivel del equipo: {team_level}
    Tamaño del equipo: {team_size} personas
    Sector: {sector}
    Escala actual: {scale}
    Stack tecnológico: {tech_stack}
    Principales preocupaciones: {concerns}

    ARQUITECTURA A REVISAR:
    {architecture}
"""

prompt = PromptTemplate(
    input_variables=[
        "architecture", "system_type", "team_level", "team_size",
        "sector", "scale", "tech_stack", "concerns"
    ],
    template=template,
)


def load_LLM():
    llm = ChatOllama(model="mistral", temperature=0.3)
    return llm


# Configuración de página
st.set_page_config(page_title="Revisor de Arquitectura de Software", page_icon="🏗️")
st.header("🏗️ Revisor de Arquitectura de Software con IA")

col1, col2 = st.columns(2)
with col1:
    st.markdown("Detecta antipatrones, riesgos y mejoras en tu arquitectura de software.")
with col2:
    st.write("Desarrollado con IA local mediante [Ollama](https://ollama.com)")


# Sección 1: Contexto del sistema
st.markdown("## 1. Contexto del sistema")

col1, col2 = st.columns(2)
with col1:
    system_type = st.selectbox(
        "Tipo de sistema",
        (
            "Monolito",
            "Microservicios",
            "Serverless",
            "Event-driven",
            "Monorepo",
            "Híbrido (Monolito + Microservicios)",
            "Otro",
        )
    )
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
with col2:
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
    tech_stack = st.text_input(
        "Stack tecnológico principal",
        placeholder="Ej: Python, FastAPI, PostgreSQL, Redis, Docker, AWS"
    )


# Sección 2: Contexto del equipo
st.markdown("## 2. Contexto del equipo")

col1, col2, col3 = st.columns(3)
with col1:
    team_level = st.selectbox(
        "Nivel del equipo",
        (
            "Junior / Equipo pequeño",
            "Mid / Equipo mediano",
            "Senior / Equipo grande",
        )
    )
with col2:
    team_size = st.number_input(
        "Número de desarrolladores",
        min_value=1,
        max_value=500,
        value=5,
        step=1
    )
with col3:
    concerns = st.multiselect(
        "Principales preocupaciones",
        (
            "Escalabilidad",
            "Rendimiento",
            "Seguridad",
            "Mantenibilidad",
            "Coste de infraestructura",
            "Tiempo de despliegue",
            "Observabilidad",
            "Resiliencia / Alta disponibilidad",
            "Deuda técnica",
            "Velocidad de desarrollo",
        ),
        default=["Escalabilidad", "Mantenibilidad"]
    )


# Sección 3: Descripción de la arquitectura
st.markdown("## 3. Describe tu arquitectura")
st.caption("Puedes usar texto libre, pseudocódigo, listas de componentes o una combinación.")

input_architecture = st.text_area(
    label="Arquitectura",
    label_visibility="collapsed",
    placeholder="""Ejemplo de descripción:

Tenemos una aplicación Django monolítica desplegada en un único servidor EC2.
La base de datos es un PostgreSQL también en el mismo servidor.
Los usuarios suben imágenes que se procesan síncronamente en la misma request.
Usamos Nginx como reverse proxy. No tenemos caché.
Los deploys se hacen con FTP directamente al servidor de producción.
Tenemos un único entorno (no hay staging).
Los logs se guardan en ficheros locales en el servidor.
Actualmente tenemos 5.000 usuarios y estamos creciendo un 20% mensual.""",
    height=300,
    key="input_architecture"
)

if input_architecture:
    word_count = len(input_architecture.split())
    st.caption(f"Palabras: {word_count} / 1000")
    if word_count > 1000:
        st.warning("La descripción es demasiado larga. El máximo es de 1000 palabras.")
        st.stop()
    if word_count < 20:
        st.warning("La descripción es demasiado corta. Añade más detalle para obtener un análisis útil.")
        st.stop()

# Validaciones
missing_fields = []
if not input_architecture:
    missing_fields.append("descripción de la arquitectura")
if not tech_stack:
    missing_fields.append("stack tecnológico")
if not concerns:
    missing_fields.append("preocupaciones principales")

if missing_fields:
    st.info(f"Completa los siguientes campos para continuar: {', '.join(missing_fields)}.")

# Salida
st.markdown("---")
st.markdown("### ✅ Análisis de Arquitectura")

if st.button("Analizar arquitectura", type="primary", disabled=bool(missing_fields)):
    with st.spinner("Analizando tu arquitectura..."):
        llm = load_LLM()

        prompt_formatted = prompt.format(
            architecture=input_architecture,
            system_type=system_type,
            team_level=team_level,
            team_size=team_size,
            sector=sector,
            scale=scale,
            tech_stack=tech_stack,
            concerns=", ".join(concerns),
        )

        response = llm.invoke([HumanMessage(content=prompt_formatted)])
        result = response.content

    st.success("¡Análisis completado!")
    st.markdown(result)

    col1, col2 = st.columns(2)
    with col1:
        st.download_button(
            label="📥 Descargar análisis (.md)",
            data=result,
            file_name="revision_arquitectura.md",
            mime="text/markdown"
        )
    with col2:
        st.download_button(
            label="📄 Descargar análisis (.txt)",
            data=result,
            file_name="revision_arquitectura.txt",
            mime="text/plain"
        )