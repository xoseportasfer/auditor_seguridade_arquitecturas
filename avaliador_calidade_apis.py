import streamlit as st
from langchain import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage


template = """
    Eres un experto en diseño de APIs REST y GraphQL con más de 15 años
    de experiencia diseñando, revisando y estandarizando APIs en empresas
    de producto y consultoría tecnológica de primer nivel.

    Conoces en profundidad las guías de diseño de API de:
    - Google API Design Guide
    - Microsoft REST API Guidelines
    - Zalando RESTful API Guidelines
    - OpenAPI Specification 3.x
    - JSON:API specification
    - RFC 7807 (Problem Details for HTTP APIs)

    Tu objetivo es:
    - Analizar la especificación o descripción de API proporcionada
    - Evaluar la calidad del diseño contra principios REST y mejores prácticas
    - Detectar antipatrones, inconsistencias y problemas de diseño
    - Generar ejemplos concretos de refactorización para cada problema
    - Proporcionar un informe priorizado y accionable
    - Adaptar las recomendaciones al estilo de API ({api_style}) y sector ({sector})

    Criterios de evaluación:

    NOMENCLATURA Y ESTRUCTURA:
    - Recursos en plural y sustantivos (no verbos en URLs)
    - Jerarquía de recursos coherente y sin anidamiento excesivo (máx. 2-3 niveles)
    - Nombres en kebab-case para URLs, camelCase o snake_case consistente en bodies
    - Versionado claro y consistente (/v1/, header, content negotiation)

    MÉTODOS HTTP Y SEMÁNTICA:
    - Uso correcto de GET, POST, PUT, PATCH, DELETE, HEAD, OPTIONS
    - Idempotencia correcta en PUT y DELETE
    - GET nunca modifica estado
    - POST para creación, PUT para reemplazo completo, PATCH para actualización parcial

    CÓDIGOS DE RESPUESTA:
    - 200 OK, 201 Created, 204 No Content usados correctamente
    - 400 Bad Request con detalle del error
    - 401 Unauthorized vs 403 Forbidden correctamente diferenciados
    - 404 Not Found vs 422 Unprocessable Entity
    - 429 Too Many Requests para rate limiting
    - 500 Internal Server Error nunca expone detalles internos

    ANTIPATRONES A DETECTAR:
    - Chatty API: demasiadas llamadas para una operación lógica
    - Over-fetching: respuestas con más datos de los necesarios
    - Under-fetching: respuestas que obligan a hacer N+1 llamadas
    - Verbos en URLs: /getUser, /createOrder, /deleteProduct
    - IDs secuenciales expuestos (IDOR risk)
    - Ausencia de paginación en colecciones
    - Ausencia de filtrado, ordenación y búsqueda en colecciones
    - Respuestas sin estructura de error estándar
    - Ausencia de versionado o versionado inconsistente
    - Mezcla de convenciones (snake_case y camelCase en el mismo API)
    - Endpoints que hacen demasiadas cosas (baja cohesión)
    - Ausencia de HATEOAS cuando sería útil

    SEGURIDAD:
    - Exposición de información sensible en URLs (tokens, passwords)
    - Ausencia de rate limiting mencionado
    - IDs predecibles o secuenciales
    - Ausencia de autenticación en endpoints sensibles

    DOCUMENTACIÓN Y CONTRATOS:
    - Descripción de todos los campos del request y response
    - Ejemplos de request y response completos
    - Documentación de todos los códigos de error posibles
    - Schemas reutilizables y bien nombrados

    Estructura tu respuesta SIEMPRE así:

    ## 📊 Scorecard de calidad de API

    Tabla de puntuación de 0 a 10 por categoría:
    | Categoría | Puntuación | Nivel | Observación principal |
    Categorías: Nomenclatura, Semántica HTTP, Códigos de respuesta,
    Consistencia, Seguridad, Rendimiento/Eficiencia, Documentación.
    Puntuación global: X/10 — Nivel: Excelente/Bueno/Mejorable/Deficiente.

    ## 🚨 Problemas detectados

    Lista ordenada de mayor a menor severidad. Para cada problema:

    ### [CRÍTICO/ALTO/MEDIO/BAJO/INFORMATIVO] Nombre del problema
    - **Antipatrón**: Nombre del antipatrón si aplica
    - **Descripción**: Qué problema concreto existe
    - **Ejemplo actual**: El endpoint o fragmento problemático tal como está
    - **Impacto**: Por qué es un problema (UX de developer, seguridad, rendimiento)
    - **Refactorización sugerida**: Cómo debería quedar con ejemplo concreto

    ## ✅ Puntos fuertes
    Lista de aspectos bien diseñados en la API actual.
    Si no hay ninguno destacable, indícalo.

    ## 🔧 Plan de mejoras priorizado

    Lista de mejoras ordenadas por impacto y esfuerzo:
    | Mejora | Prioridad | Esfuerzo | Impacto | Breaking change |
    Indicar si cada mejora es un breaking change o retrocompatible.

    ## 📐 Guía de estilo recomendada
    Resumen de las convenciones que debería seguir esta API de forma
    consistente, basadas en los problemas detectados y el estilo {api_style}.

    ## 🔄 Endpoints refactorizados
    Para los 3-5 endpoints más problemáticos, muestra el antes y el después
    completo (URL, método, request body, response body, códigos de estado).

    ## 📚 Referencias y recursos
    Guías, especificaciones y herramientas relevantes para los problemas
    detectados en esta API concreta.

    ---
    Estilo de API: {api_style}
    Sector: {sector}
    Madurez del equipo: {team_maturity}
    Audiencia de la API: {api_audience}
    Formato de entrada: {input_format}
    Stack tecnológico: {tech_stack}

    API A EVALUAR:
    {api_spec}
"""

prompt = PromptTemplate(
    input_variables=[
        "api_spec", "api_style", "sector",
        "team_maturity", "api_audience",
        "input_format", "tech_stack"
    ],
    template=template,
)


def load_LLM():
    llm = ChatOllama(model="mistral", temperature=0.2)
    return llm


# Configuración de página
st.set_page_config(
    page_title="Evaluador de Calidad de APIs",
    page_icon="🔌"
)
st.header("🔌 Evaluador de Calidad de APIs con IA")
st.caption(
    "Evalúa tu API contra criterios REST, detecta antipatrones "
    "y obtén ejemplos concretos de refactorización."
)

col1, col2 = st.columns(2)
with col1:
    st.markdown("Análisis basado en Google API Guide, Microsoft REST Guidelines y Zalando.")
with col2:
    st.write("Desarrollado con IA local mediante [Ollama](https://ollama.com)")


# Sección 1: Configuración
st.markdown("## 1. Configuración")

col1, col2 = st.columns(2)
with col1:
    api_style = st.selectbox(
        "Estilo de API",
        (
            "REST estándar",
            "REST + JSON:API",
            "REST + HATEOAS",
            "GraphQL",
            "gRPC / Protobuf",
            "REST + OpenAPI 3.x",
        )
    )
    api_audience = st.selectbox(
        "Audiencia de la API",
        (
            "Interna (equipo propio)",
            "Partners / B2B",
            "Pública / terceros",
            "Móvil (iOS / Android)",
            "Mixta (interna + externa)",
        )
    )
with col2:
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
            "Otro",
        )
    )
    team_maturity = st.selectbox(
        "Madurez del equipo",
        (
            "Junior (primeras APIs)",
            "Mid (experiencia media)",
            "Senior (APIs en producción)",
        )
    )

tech_stack = st.text_input(
    "Stack tecnológico",
    placeholder="Ej: Python, FastAPI, PostgreSQL, AWS API Gateway"
)


# Sección 2: Formato de entrada
st.markdown("## 2. Especificación de la API")

input_format = st.radio(
    "¿Cómo vas a describir tu API?",
    (
        "Descripción en lenguaje natural",
        "Especificación OpenAPI (YAML/JSON)",
        "Lista de endpoints",
        "Código fuente (rutas del router)",
    ),
    horizontal=True
)

# Placeholder adaptado al formato elegido
placeholders = {
    "Descripción en lenguaje natural": """Describe tu API en texto libre. Ejemplo:

Tenemos una API de gestión de pedidos. Los endpoints principales son:
- GET /getOrders — devuelve todos los pedidos del sistema sin paginación
- POST /createOrder — crea un nuevo pedido
- GET /getOrderById?id=123 — devuelve un pedido por ID
- POST /deleteOrder — elimina un pedido (usamos POST porque el frontend
  no soporta DELETE)
- GET /getUserOrders?userId=456 — devuelve pedidos de un usuario
- POST /updateOrderStatus — actualiza el estado de un pedido""",

    "Especificación OpenAPI (YAML/JSON)": """Pega tu especificación OpenAPI aquí. Ejemplo:

openapi: 3.0.0
info:
  title: Orders API
  version: 1.0.0
paths:
  /getOrders:
    get:
      summary: Get all orders
      responses:
        '200':
          description: Success
  /createOrder:
    post:
      summary: Create order
      requestBody:
        content:
          application/json:
            schema:
              type: object""",

    "Lista de endpoints": """Lista tus endpoints con método y descripción. Ejemplo:

GET    /api/getUsers              → obtiene todos los usuarios
POST   /api/createUser            → crea un usuario
GET    /api/getUserById/:id       → obtiene usuario por ID
POST   /api/deleteUser            → elimina usuario
POST   /api/updateUser            → actualiza usuario
GET    /api/getUserOrders/:userId → pedidos de un usuario
POST   /api/login                 → autentica usuario
GET    /api/getProducts           → obtiene productos sin filtros
GET    /api/searchProducts        → búsqueda de productos""",

    "Código fuente (rutas del router)": """Pega el código de tus rutas. Ejemplo (FastAPI):

@app.get("/getUsers")
async def get_users():
    return db.query(User).all()

@app.post("/createUser")
async def create_user(data: dict):
    user = User(**data)
    db.add(user)
    return user

@app.post("/deleteUser")
async def delete_user(data: dict):
    db.delete(db.get(User, data["id"]))
    return {"ok": True}

@app.post("/updateUser")
async def update_user(data: dict):
    user = db.get(User, data["id"])
    for k, v in data.items():
        setattr(user, k, v)
    return user"""
}

api_spec = st.text_area(
    label="Especificación",
    label_visibility="collapsed",
    placeholder=placeholders[input_format],
    height=300,
    key="api_spec"
)

if api_spec:
    word_count = len(api_spec.split())
    st.caption(f"Palabras / tokens: {word_count} / 1200")
    if word_count > 1200:
        st.warning("La especificación es demasiado larga. El máximo es de 1200 palabras.")
        st.stop()
    if word_count < 15:
        st.warning("La especificación es demasiado corta. Añade más detalle.")
        st.stop()

# Validaciones
missing_fields = []
if not api_spec:
    missing_fields.append("especificación de la API")
if not tech_stack:
    missing_fields.append("stack tecnológico")

if missing_fields:
    st.info(f"Completa los siguientes campos para continuar: {', '.join(missing_fields)}.")

# Salida
st.markdown("---")
st.markdown("### ✅ Informe de calidad de API")

if st.button("Evaluar API", type="primary", disabled=bool(missing_fields)):
    with st.spinner("Analizando tu API contra criterios REST..."):
        llm = load_LLM()

        prompt_formatted = prompt.format(
            api_spec=api_spec,
            api_style=api_style,
            sector=sector,
            team_maturity=team_maturity,
            api_audience=api_audience,
            input_format=input_format,
            tech_stack=tech_stack,
        )

        response = llm.invoke([HumanMessage(content=prompt_formatted)])
        result = response.content

    st.success("¡Evaluación completada!")
    st.markdown(result)

    safe_style = api_style.lower().replace(" ", "_").replace("/", "").replace("+", "")
    col1, col2 = st.columns(2)
    with col1:
        st.download_button(
            label="📥 Descargar informe (.md)",
            data=result,
            file_name=f"evaluacion_api_{safe_style}.md",
            mime="text/markdown"
        )
    with col2:
        st.download_button(
            label="📄 Descargar informe (.txt)",
            data=result,
            file_name=f"evaluacion_api_{safe_style}.txt",
            mime="text/plain"
        )