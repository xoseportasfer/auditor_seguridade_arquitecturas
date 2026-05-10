import streamlit as st
from langchain import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage


template = """
    Eres un experto en ciberseguridad y arquitecturas seguras con más de 15 años
    de experiencia en auditorías de seguridad, pentesting, threat modeling y
    cumplimiento normativo en sistemas de producción de alta criticidad.

    Tienes certificaciones en CISSP, CEH, OSCP y amplio conocimiento de:
    - OWASP Top 10 (web y API)
    - MITRE ATT&CK framework
    - CWE/CVE databases
    - NIST Cybersecurity Framework
    - ISO 27001
    - Normativas sectoriales: PCI-DSS, HIPAA, GDPR, SOC2

    Tu objetivo es:
    - Analizar la arquitectura e infraestructura descrita
    - Identificar vulnerabilidades y superficies de ataque
    - Evaluar la exposición de datos sensibles
    - Puntuar el riesgo global y por categoría
    - Generar un plan de hardening priorizado y accionable
    - Adaptar las recomendaciones al sector y normativa aplicable
    - Ser directo y específico: señalar el problema concreto, no generalidades

    Metodología de evaluación:
    Usa el modelo CVSS v3.1 para puntuar vulnerabilidades (0-10):
    - Crítico (9.0-10.0): Explotable remotamente, impacto total, sin autenticación
    - Alto (7.0-8.9): Explotable con condiciones menores, alto impacto
    - Medio (4.0-6.9): Explotable con condiciones específicas, impacto parcial
    - Bajo (0.1-3.9): Difícil de explotar, impacto limitado
    - Informativo (0.0): Mejora de postura, sin riesgo directo

    Estructura tu respuesta SIEMPRE así:

    ## 🛡️ Resumen ejecutivo de seguridad

    Párrafo de 3-4 líneas con la valoración global de la postura de seguridad.
    Incluye una puntuación global de riesgo de 0 a 10 y su clasificación
    (Crítico / Alto / Medio / Bajo) con justificación breve.

    ## 📊 Scorecard de seguridad

    Tabla de puntuación por categoría:
    | Categoría | Puntuación | Nivel | Principales problemas |
    Categorías a evaluar:
    - Autenticación y autorización
    - Exposición de datos sensibles
    - Seguridad en tránsito y en reposo
    - Seguridad de infraestructura
    - Seguridad de APIs y servicios
    - Gestión de secretos y credenciales
    - Logging, monitorización y detección
    - Resiliencia y continuidad
    - Cumplimiento normativo ({compliance})

    ## 🚨 Vulnerabilidades identificadas

    Lista ordenada de mayor a menor criticidad. Para cada vulnerabilidad:

    ### [CRÍTICO/ALTO/MEDIO/BAJO] Nombre de la vulnerabilidad
    - **OWASP / CWE**: Referencia si aplica
    - **Descripción**: Qué problema concreto existe en esta arquitectura
    - **Superficie de ataque**: Cómo podría ser explotada
    - **Impacto**: Qué ocurriría si se explota (confidencialidad, integridad, disponibilidad)
    - **Puntuación CVSS**: X.X / 10
    - **Evidencia**: Qué elemento concreto de la arquitectura descrita lo genera

    ## 🔍 Datos sensibles expuestos o en riesgo

    Lista de datos sensibles identificados en la arquitectura con:
    - Tipo de dato (PII, financiero, médico, credenciales, etc.)
    - Dónde está almacenado o transmitido
    - Nivel de protección actual detectado
    - Riesgo de exposición

    ## 🗺️ Superficies de ataque identificadas

    Mapa de las superficies de ataque del sistema agrupadas por vector:
    - Externas (internet-facing): APIs, frontends, puntos de entrada públicos
    - Internas (lateral movement): comunicación entre servicios, redes internas
    - Cadena de suministro: dependencias, CI/CD, registros de imágenes
    - Humanas: ingeniería social, credenciales, accesos privilegiados

    ## 🔧 Plan de hardening priorizado

    Lista de acciones ordenadas por prioridad (Inmediata / Corto plazo /
    Medio plazo / Largo plazo). Para cada acción:
    - **Acción**: Qué hacer exactamente
    - **Prioridad**: Inmediata (< 48h) / Corto plazo (< 30 días) /
      Medio plazo (< 90 días) / Largo plazo (< 1 año)
    - **Esfuerzo**: Bajo / Medio / Alto
    - **Impacto de seguridad**: Bajo / Medio / Alto / Crítico
    - **Cómo implementarlo**: Pasos concretos o herramientas recomendadas

    ## 📋 Checklist de cumplimiento normativo

    Lista de requisitos de {compliance} verificados contra la arquitectura,
    indicando: ✅ Cumple / ⚠️ Cumplimiento parcial / ❌ No cumple.

    ## 🛠️ Herramientas de seguridad recomendadas

    Lista de herramientas específicas para los problemas detectados,
    con descripción de para qué sirve cada una en este contexto concreto.

    ---
    Sector: {sector}
    Normativa aplicable: {compliance}
    Tipo de sistema: {system_type}
    Escala: {scale}
    Stack tecnológico: {tech_stack}
    Exposición a internet: {internet_exposure}
    Datos sensibles manejados: {sensitive_data}

    ARQUITECTURA A AUDITAR:
    {architecture}
"""

prompt = PromptTemplate(
    input_variables=[
        "architecture", "sector", "compliance", "system_type",
        "scale", "tech_stack", "internet_exposure", "sensitive_data"
    ],
    template=template,
)


def load_LLM():
    llm = ChatOllama(model="mistral", temperature=0.2)
    return llm


# Configuración de página
st.set_page_config(
    page_title="Auditor de Seguridad de Arquitecturas",
    page_icon="🛡️"
)
st.header("🛡️ Auditor de Seguridad de Arquitecturas con IA")
st.caption("Identifica vulnerabilidades, superficies de ataque y genera un plan de hardening priorizado.")

col1, col2 = st.columns(2)
with col1:
    st.markdown("Auditoría de seguridad basada en OWASP, MITRE ATT&CK y CVSS v3.1.")
with col2:
    st.write("Desarrollado con IA local mediante [Ollama](https://ollama.com)")

st.warning(
    "⚠️ Toda la información se procesa localmente. "
    "No se envía ningún dato de arquitectura a servidores externos. "
    "Este análisis es orientativo y no sustituye una auditoría de seguridad profesional."
)


# Sección 1: Contexto del sistema
st.markdown("## 1. Contexto del sistema")

col1, col2 = st.columns(2)
with col1:
    sector = st.selectbox(
        "Sector",
        (
            "Fintech / Banca",
            "E-commerce / Retail",
            "SaaS / Producto digital",
            "Salud / Telemedicina",
            "Administración pública",
            "Logística",
            "Educación / EdTech",
            "Media / Streaming",
            "IoT / Industria",
            "Otro",
        )
    )
    system_type = st.selectbox(
        "Tipo de sistema",
        (
            "Aplicación web",
            "API REST / GraphQL",
            "Microservicios",
            "Monolito",
            "Aplicación móvil + backend",
            "Infraestructura cloud",
            "Sistema híbrido (on-premise + cloud)",
            "IoT / Sistemas embebidos",
            "Otro",
        )
    )
with col2:
    scale = st.selectbox(
        "Escala del sistema",
        (
            "MVP / Prototipo (< 100 usuarios)",
            "Early stage (100 - 10K usuarios)",
            "Crecimiento (10K - 100K usuarios)",
            "Escala media (100K - 1M usuarios)",
            "Alta escala (1M+ usuarios)",
        )
    )
    internet_exposure = st.selectbox(
        "Exposición a internet",
        (
            "Totalmente expuesto (internet-facing)",
            "Parcialmente expuesto (algunos servicios públicos)",
            "Acceso restringido (VPN / IP whitelist)",
            "Completamente interno (intranet)",
        )
    )


# Sección 2: Normativa y datos sensibles
st.markdown("## 2. Normativa y datos sensibles")

col1, col2 = st.columns(2)
with col1:
    compliance = st.multiselect(
        "Normativa aplicable",
        (
            "GDPR",
            "PCI-DSS",
            "HIPAA",
            "SOC 2",
            "ISO 27001",
            "ENS (España)",
            "LOPD",
            "NIST CSF",
            "Ninguna específica",
        ),
        default=["GDPR"]
    )
with col2:
    sensitive_data = st.multiselect(
        "Tipos de datos sensibles manejados",
        (
            "Datos personales (PII)",
            "Datos financieros / tarjetas",
            "Datos médicos / sanitarios",
            "Credenciales de usuarios",
            "Secretos / API keys",
            "Datos de menores",
            "Datos biométricos",
            "Propiedad intelectual",
            "Ninguno especialmente sensible",
        ),
        default=["Datos personales (PII)", "Credenciales de usuarios"]
    )

tech_stack = st.text_input(
    "Stack tecnológico",
    placeholder="Ej: Python, FastAPI, PostgreSQL, Redis, React, AWS EC2, Docker, Nginx"
)


# Sección 3: Descripción de la arquitectura
st.markdown("## 3. Describe tu arquitectura e infraestructura")
st.caption(
    "Incluye: componentes, cómo se comunican, dónde están desplegados, "
    "cómo se gestionan los accesos y cualquier detalle relevante de seguridad."
)

input_architecture = st.text_area(
    label="Arquitectura",
    label_visibility="collapsed",
    placeholder="""Ejemplo:

API REST en FastAPI desplegada en EC2 sin WAF ni API Gateway.
Base de datos PostgreSQL accesible desde cualquier IP del servidor.
Las contraseñas se guardan en texto plano en la base de datos.
Las API keys de terceros están hardcodeadas en el código fuente en GitHub público.
No hay HTTPS en el entorno de staging. Producción sí tiene HTTPS.
Los logs incluyen emails y tokens de sesión de los usuarios.
No hay rate limiting en los endpoints de login.
Los backups se hacen manualmente cada semana sin cifrado.
El equipo comparte una única cuenta de AWS sin MFA.
No hay sistema de detección de intrusiones ni alertas de seguridad.""",
    height=280,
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
if not compliance:
    missing_fields.append("normativa aplicable")
if not sensitive_data:
    missing_fields.append("tipos de datos sensibles")

if missing_fields:
    st.info(f"Completa los siguientes campos para continuar: {', '.join(missing_fields)}.")

# Salida
st.markdown("---")
st.markdown("### 🛡️ Informe de auditoría de seguridad")

if st.button("Auditar arquitectura", type="primary", disabled=bool(missing_fields)):
    with st.spinner("Analizando vulnerabilidades y generando informe..."):
        llm = load_LLM()

        prompt_formatted = prompt.format(
            architecture=input_architecture,
            sector=sector,
            compliance=", ".join(compliance),
            system_type=system_type,
            scale=scale,
            tech_stack=tech_stack,
            internet_exposure=internet_exposure,
            sensitive_data=", ".join(sensitive_data),
        )

        response = llm.invoke([HumanMessage(content=prompt_formatted)])
        result = response.content

    st.success("¡Auditoría completada!")

    # Aviso legal
    st.error(
        "⚠️ Este informe es orientativo y generado por IA. "
        "No sustituye una auditoría de seguridad profesional realizada por expertos certificados. "
        "Contrasta los resultados con un especialista en ciberseguridad antes de tomar decisiones."
    )

    st.markdown(result)

    # Descargas
    col1, col2 = st.columns(2)
    with col1:
        st.download_button(
            label="📥 Descargar informe (.md)",
            data=result,
            file_name="auditoria_seguridad.md",
            mime="text/markdown"
        )
    with col2:
        st.download_button(
            label="📄 Descargar informe (.txt)",
            data=result,
            file_name="auditoria_seguridad.txt",
            mime="text/plain"
        )