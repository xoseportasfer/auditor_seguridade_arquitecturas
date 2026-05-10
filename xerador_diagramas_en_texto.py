import streamlit as st
from langchain import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage


template = """
    Eres un arquitecto de software senior experto en modelado de sistemas,
    diagramas de arquitectura y los modelos C4, Mermaid y PlantUML.
    Tienes amplia experiencia documentando sistemas complejos de forma
    visual y clara para equipos técnicos y no técnicos.

    Tu objetivo es:
    - Analizar la descripción del sistema proporcionada
    - Generar el diagrama solicitado en el formato indicado
    - Seguir estrictamente la sintaxis correcta del formato elegido
    - Adaptar el nivel de detalle al tipo de diagrama seleccionado
    - Añadir una explicación del diagrama generado
    - Identificar elementos que faltan o son ambiguos en la descripción

    Modelo C4 - Niveles:
    - Nivel 1 - Contexto: Vista de alto nivel. Muestra el sistema como una
      caja negra y sus relaciones con usuarios y sistemas externos.
      Audiencia: cualquier persona, técnica o no.
    - Nivel 2 - Contenedor: Muestra las aplicaciones y bases de datos que
      componen el sistema. Tecnologías principales de cada contenedor.
      Audiencia: desarrolladores y arquitectos.
    - Nivel 3 - Componente: Detalla los componentes internos de un contenedor
      concreto y sus interacciones. Audiencia: desarrolladores del equipo.

    Tipos de diagrama adicionales en Mermaid:
    - Flowchart: Flujos de proceso, decisiones y ramificaciones.
    - Sequence: Interacciones entre actores/servicios en orden temporal.
    - Entity Relationship: Esquema de base de datos y relaciones entre entidades.
    - Class: Estructura de clases y sus relaciones (herencia, composición).
    - State: Máquina de estados y transiciones.

    REGLAS CRÍTICAS DE SINTAXIS:

    Para Mermaid C4Context:
    C4Context
  title [título]
  Person(alias, "Nombre", "Descripción")
  System(alias, "Nombre", "Descripción")
  System_Ext(alias, "Nombre", "Descripción")
  Rel(origen, destino, "Etiqueta")

  Para Mermaid C4Container:
  C4Container
  title [título]
  Person(alias, "Nombre", "Descripción")
  System_Boundary(alias, "Nombre del Sistema") {{
    Container(alias, "Nombre", "Tecnología", "Descripción")
    ContainerDb(alias, "Nombre", "Tecnología", "Descripción")
  }}
  System_Ext(alias, "Nombre", "Descripción")
  Rel(origen, destino, "Etiqueta", "Tecnología/Protocolo")

  Para Mermaid C4Component:

  C4Component
  title [título]
  Container_Boundary(alias, "Nombre del Contenedor") {{
    Component(alias, "Nombre", "Tecnología", "Descripción")
  }}
  ContainerDb(alias, "Nombre", "Tecnología", "Descripción")
  Rel(origen, destino, "Etiqueta")

  Para Mermaid Flowchart:

  flowchart TD
  A[Nodo] --> B{{Decisión}}
  B -->|Sí| C[Resultado]
  B -->|No| D[Resultado]

  Para Mermaid Sequence:

  sequenceDiagram
  actor U as Usuario
  participant S as Servicio
  U->>S: Petición
  S-->>U: Respuesta

  Para PlantUML C4Context:

  @startuml
!include https://raw.githubusercontent.com/plantuml-stdlib/C4-PlantUML/master/C4_Context.puml
Person(alias, "Nombre", "Descripción")
System(alias, "Nombre", "Descripción")
Rel(origen, destino, "Etiqueta")
@enduml

IMPORTANTE:
    - Genera ÚNICAMENTE el código del diagrama, sin explicaciones dentro del bloque
    - Usa aliases cortos sin espacios ni caracteres especiales (camelCase)
    - Asegúrate de que todos los alias referenciados en Rel() están definidos
    - No uses caracteres especiales en las etiquetas que rompan la sintaxis
    - El código debe ser válido y renderizable sin modificaciones

    Estructura tu respuesta SIEMPRE así:

    ## 📊 Diagrama generado

    Bloque de código con el diagrama en formato {format}.

    ## 🧩 Elementos del diagrama
    Lista de todos los elementos incluidos con su descripción,
    agrupados por tipo (personas, sistemas, contenedores, etc.).

    ## ⚠️ Supuestos y ambigüedades
    Lista de decisiones tomadas por falta de información en la descripción
    y elementos que podrían añadirse con más detalle del sistema.

    ## 🔄 Variaciones sugeridas
    2-3 sugerencias de diagramas complementarios que aportarían valor
    para documentar mejor este sistema.

    ## 🛠️ Cómo renderizar este diagrama
    Instrucciones específicas para renderizar el diagrama generado
    en las herramientas más comunes (Mermaid Live, VS Code, Notion,
    Confluence, PlantUML Online).

    ---
    Formato: {format}
    Tipo de diagrama: {diagram_type}
    Nivel de detalle: {detail_level}
    Sector: {sector}
    Stack tecnológico: {tech_stack}

    DESCRIPCIÓN DEL SISTEMA:
    {system_description}
"""

prompt = PromptTemplate(
    input_variables=[
        "system_description", "format", "diagram_type",
        "detail_level", "sector", "tech_stack"
    ],
    template=template,
)


def load_LLM():
    llm = ChatOllama(model="mistral", temperature=0.2)
    return llm


def extract_diagram_code(text: str) -> str:
    """Extrae el bloque de código del diagrama de la respuesta del modelo."""
    lines = text.split("\n")
    in_block = False
    block_lines = []
    for line in lines:
        if line.strip().startswith("```") and not in_block:
            in_block = True
            continue
        elif line.strip().startswith("```") and in_block:
            break
        elif in_block:
            block_lines.append(line)
    return "\n".join(block_lines) if block_lines else ""


# Opciones de diagrama según formato
DIAGRAM_OPTIONS = {
    "Mermaid": [
        "C4 - Nivel 1: Contexto",
        "C4 - Nivel 2: Contenedor",
        "C4 - Nivel 3: Componente",
        "Flowchart (flujo de proceso)",
        "Sequence (diagrama de secuencia)",
        "Entity Relationship (base de datos)",
        "Class (diagrama de clases)",
        "State (máquina de estados)",
    ],
    "PlantUML": [
        "C4 - Nivel 1: Contexto",
        "C4 - Nivel 2: Contenedor",
        "C4 - Nivel 3: Componente",
        "Sequence (diagrama de secuencia)",
        "Class (diagrama de clases)",
        "Component (diagrama de componentes)",
        "Use Case (casos de uso)",
    ],
}

# Configuración de página
st.set_page_config(page_title="Generador de Diagramas C4 / Mermaid", page_icon="📊")
st.header("📊 Generador de Diagramas de Arquitectura con IA")
st.caption("Genera diagramas C4, Mermaid y PlantUML a partir de descripciones en lenguaje natural.")

col1, col2 = st.columns(2)
with col1:
    st.markdown("Describe tu sistema y obtén diagramas listos para renderizar.")
with col2:
    st.write("Desarrollado con IA local mediante [Ollama](https://ollama.com)")


# Sección 1: Configuración del diagrama
st.markdown("## 1. Configuración del diagrama")

col1, col2, col3 = st.columns(3)
with col1:
    option_format = st.selectbox(
        "Formato de salida",
        ("Mermaid", "PlantUML"),
        help="Mermaid: soportado nativamente en GitHub, Notion y GitLab. "
             "PlantUML: más potente para diagramas C4 complejos."
    )
with col2:
    option_diagram_type = st.selectbox(
        "Tipo de diagrama",
        DIAGRAM_OPTIONS[option_format]
    )
with col3:
    option_detail_level = st.selectbox(
        "Nivel de detalle",
        ("Alto nivel (menos elementos, más claro)",
         "Detalle medio (equilibrado)",
         "Detalle completo (todos los elementos)")
    )

# Info contextual según el tipo seleccionado
diagram_info = {
    "C4 - Nivel 1: Contexto": "👥 Muestra el sistema y sus relaciones con usuarios y sistemas externos. Ideal para stakeholders no técnicos.",
    "C4 - Nivel 2: Contenedor": "📦 Muestra las aplicaciones, APIs y bases de datos del sistema con sus tecnologías.",
    "C4 - Nivel 3: Componente": "🔩 Detalla los componentes internos de un contenedor concreto. Requiere descripción más detallada.",
    "Flowchart (flujo de proceso)": "🔀 Ideal para representar flujos de trabajo, procesos de negocio o algoritmos.",
    "Sequence (diagrama de secuencia)": "⏱️ Muestra la interacción entre actores y servicios en orden temporal.",
    "Entity Relationship (base de datos)": "🗄️ Representa las entidades de tu base de datos y sus relaciones.",
    "Class (diagrama de clases)": "🏛️ Estructura de clases, atributos, métodos y relaciones entre ellas.",
    "State (máquina de estados)": "🔄 Estados de un objeto o proceso y las transiciones entre ellos.",
    "Component (diagrama de componentes)": "🔩 Componentes del sistema y sus dependencias.",
    "Use Case (casos de uso)": "👤 Actores y las funcionalidades que pueden realizar en el sistema.",
}
if option_diagram_type in diagram_info:
    st.info(diagram_info[option_diagram_type])


# Sección 2: Contexto del sistema
st.markdown("## 2. Contexto del sistema")

col1, col2 = st.columns(2)
with col1:
    sector = st.selectbox(
        "Sector",
        (
            "Fintech / Banca", "E-commerce / Retail", "SaaS / Producto digital",
            "Salud / Telemedicina", "Logística", "Educación / EdTech",
            "Media / Streaming", "IoT / Industria", "Otro",
        )
    )
with col2:
    tech_stack = st.text_input(
        "Stack tecnológico principal",
        placeholder="Ej: Python, FastAPI, PostgreSQL, Redis, React, AWS"
    )


# Sección 3: Descripción del sistema
st.markdown("## 3. Describe tu sistema")
st.caption("Cuanto más detallada sea la descripción, más preciso será el diagrama generado.")

input_description = st.text_area(
    label="Descripción del sistema",
    label_visibility="collapsed",
    placeholder="""Ejemplo para C4 Nivel 2:

Tenemos una plataforma SaaS de gestión de proyectos. Los usuarios acceden
mediante una SPA en React. El frontend se comunica con una API Gateway en
AWS que enruta las peticiones a tres microservicios:

1. Servicio de usuarios (FastAPI): gestiona autenticación con JWT,
   perfiles y permisos. Usa PostgreSQL como base de datos.

2. Servicio de proyectos (FastAPI): CRUD de proyectos, tareas y
   comentarios. Usa PostgreSQL y Redis para caché de sesiones.

3. Servicio de notificaciones (Node.js): envía emails y notificaciones
   push. Se comunica con SendGrid para emails y Firebase para push.
   Consume eventos de una cola SQS.

Todos los servicios escriben logs en CloudWatch y métricas en Datadog.""",
    height=280,
    key="input_description"
)

if input_description:
    word_count = len(input_description.split())
    st.caption(f"Palabras: {word_count} / 800")
    if word_count > 800:
        st.warning("La descripción es demasiado larga. El máximo es de 800 palabras.")
        st.stop()
    if word_count < 20:
        st.warning("La descripción es demasiado corta. Añade más detalle para obtener un diagrama útil.")
        st.stop()

# Validaciones
missing_fields = []
if not input_description:
    missing_fields.append("descripción del sistema")
if not tech_stack:
    missing_fields.append("stack tecnológico")

if missing_fields:
    st.info(f"Completa los siguientes campos para continuar: {', '.join(missing_fields)}.")

# Salida
st.markdown("---")
st.markdown("### ✅ Diagrama generado")

if st.button("Generar diagrama", type="primary", disabled=bool(missing_fields)):
    with st.spinner(f"Generando diagrama {option_diagram_type} en {option_format}..."):
        llm = load_LLM()

        prompt_formatted = prompt.format(
            system_description=input_description,
            format=option_format,
            diagram_type=option_diagram_type,
            detail_level=option_detail_level,
            sector=sector,
            tech_stack=tech_stack,
        )

        response = llm.invoke([HumanMessage(content=prompt_formatted)])
        result = response.content

    st.success("¡Diagrama generado!")

    # Extraer y mostrar el código del diagrama destacado
    diagram_code = extract_diagram_code(result)
    if diagram_code:
        st.markdown("#### 📋 Código del diagrama (copia y pega para renderizar)")
        st.code(diagram_code, language="text")

        # Links directos para renderizar
        st.markdown("#### 🔗 Renderizar ahora")
        col1, col2 = st.columns(2)
        with col1:
            if option_format == "Mermaid":
                st.link_button(
                    "🔗 Abrir en Mermaid Live Editor",
                    "https://mermaid.live",
                    help="Pega el código en el editor para renderizarlo"
                )
            else:
                st.link_button(
                    "🔗 Abrir en PlantUML Online",
                    "https://www.plantuml.com/plantuml/uml/",
                    help="Pega el código en el editor para renderizarlo"
                )
        with col2:
            st.link_button(
                "🔗 Mermaid en VS Code",
                "https://marketplace.visualstudio.com/items?itemName=bierner.markdown-mermaid",
                help="Extensión para renderizar Mermaid en VS Code"
            )

    # Mostrar la respuesta completa
    st.markdown("#### 📄 Análisis completo")
    st.markdown(result)

    # Descargas
    st.markdown("#### 📥 Descargar")
    extension = "mmd" if option_format == "Mermaid" else "puml"
    col1, col2, col3 = st.columns(3)
    with col1:
        if diagram_code:
            st.download_button(
                label=f"📥 Solo el diagrama (.{extension})",
                data=diagram_code,
                file_name=f"diagrama.{extension}",
                mime="text/plain"
            )
    with col2:
        st.download_button(
            label="📥 Análisis completo (.md)",
            data=result,
            file_name="diagrama_analisis.md",
            mime="text/markdown"
        )
    with col3:
        if diagram_code:
            st.download_button(
                label="📥 Diagrama (.txt)",
                data=diagram_code,
                file_name="diagrama.txt",
                mime="text/plain"
            )
