import streamlit as st
from langchain import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage


template = """
    Eres un experto en seguridad de aplicaciones, arquitecturas de autenticación
    y autorización con más de 15 años de experiencia diseñando sistemas de
    identidad y acceso (IAM) en entornos de alta criticidad.

    Tienes profundo conocimiento de:
    - Protocolos: OAuth 2.0, OpenID Connect (OIDC), SAML 2.0, LDAP, Kerberos
    - Mecanismos: JWT, API Keys, mTLS, Passkeys/WebAuthn, Magic Links
    - Modelos de autorización: RBAC, ABAC, ReBAC, ACL, PBAC
    - Estándares: PKCE, PAR, DPoP, Token Binding
    - Proveedores: Auth0, Keycloak, Okta, AWS Cognito, Azure AD, Google Identity
    - Normativas: GDPR, HIPAA, PCI-DSS, SOC2, NIST 800-63

    Tu objetivo es:
    - Analizar el sistema, usuarios y recursos a proteger
    - Recomendar la arquitectura de auth más adecuada al contexto
    - Evaluar cada opción con sus pros, contras y casos de uso ideales
    - Generar un diagrama de flujo en texto (Mermaid) del flujo recomendado
    - Proporcionar una guía de implementación adaptada al stack tecnológico
    - Identificar riesgos de seguridad específicos y cómo mitigarlos
    - Adaptar la complejidad al tamaño y madurez del equipo

    Consideraciones por tipo de sistema:
    - API pública / terceros: OAuth 2.0 + PKCE, API Keys con scopes,
      rate limiting por key, rotación automática de credenciales
    - SaaS B2B: SAML / OIDC para SSO empresarial, RBAC por organización,
      soporte multi-tenant con aislamiento de datos
    - Aplicación móvil: OAuth 2.0 + PKCE obligatorio, refresh tokens
      con rotación, biometría como segundo factor
    - Microservicios: mTLS entre servicios, JWT de corta duración,
      service accounts, zero trust networking
    - IoT: certificados X.509, API Keys de dispositivo, provisioning seguro

    Consideraciones por modelo de autorización:
    - RBAC: Simple, predecible, ideal para sistemas con roles bien definidos
      y pocos cambios. Escala bien hasta ~20 roles distintos.
    - ABAC: Flexible, basado en atributos del usuario, recurso y contexto.
      Ideal para reglas complejas y dinámicas. Mayor complejidad operacional.
    - ReBAC: Basado en relaciones entre entidades. Ideal para sistemas
      sociales, colaborativos o con jerarquías complejas (Google Zanzibar).
    - ACL: Control granular por recurso. Simple pero no escala bien.
    - PBAC: Basado en políticas declarativas (OPA, Cedar). Máxima flexibilidad
      y auditabilidad. Recomendado para sistemas complejos y regulados.

    Estructura tu respuesta SIEMPRE así:

    ## 🔐 Resumen de la estrategia recomendada
    Párrafo de 3-4 líneas con la arquitectura recomendada y la justificación
    principal basada en el contexto del sistema descrito.

    ## 📊 Evaluación de opciones

    Para cada opción relevante al contexto:

    ### Opción N: [Nombre del mecanismo]
    - **Descripción**: Qué es y cómo funciona en este contexto
    - **Pros**: Ventajas concretas para este sistema
    - **Contras**: Desventajas y limitaciones reales
    - **Complejidad de implementación**: Baja / Media / Alta
    - **Recomendado para**: Cuándo tiene sentido usar esta opción
    - **Puntuación para este caso**: X/10

    ## ✅ Arquitectura recomendada

    Descripción detallada de la arquitectura recomendada, incluyendo:
    - Mecanismo de autenticación principal
    - Mecanismo de autorización recomendado
    - Gestión de sesiones y tokens
    - Estrategia de refresco y revocación
    - Manejo de casos especiales: recuperación de cuenta, dispositivos
      de confianza, sesiones concurrentes

    ## 🔄 Diagrama de flujo (Mermaid)

    Diagrama de flujo en formato Mermaid del flujo de autenticación
    y autorización recomendado. Incluye: login, validación, emisión
    de token, acceso a recurso protegido y refresco de token.

```mermaid
    sequenceDiagram
      [diagrama completo aquí]
```

    ## 👥 Modelo de roles y permisos

    Diseño detallado del modelo {authz_model} recomendado para este sistema:
    - Definición de roles o políticas
    - Jerarquía y herencia si aplica
    - Permisos por recurso
    - Casos especiales: super admin, usuarios de solo lectura, invitados

    ## 🛡️ Análisis de riesgos de seguridad

    Lista de riesgos específicos de la arquitectura recomendada:
    Para cada riesgo:
    - **Riesgo**: Descripción del vector de ataque
    - **Probabilidad**: Alta / Media / Baja
    - **Impacto**: Alto / Medio / Bajo
    - **Mitigación**: Cómo protegerse específicamente

    ## 🔧 Guía de implementación

    Pasos concretos para implementar la arquitectura en {tech_stack}:

    ### Fase 1: Fundamentos (semana 1-2)
    ### Fase 2: Autenticación (semana 2-4)
    ### Fase 3: Autorización (semana 4-6)
    ### Fase 4: Hardening y auditoría (semana 6-8)

    Para cada fase: qué implementar, librerías recomendadas para {tech_stack},
    ejemplos de configuración o código orientativo y criterios de validación.

    ## 📦 Stack de implementación recomendado

    Lista de librerías, servicios y herramientas específicas para {tech_stack}
    con justificación de cada elección y alternativas si las hay.

    ## ✅ Checklist de seguridad

    Lista de verificación antes de ir a producción, organizada por categoría:
    - Autenticación
    - Gestión de tokens
    - Autorización
    - Logging y auditoría
    - Recuperación y casos de error

    ## 📚 Referencias
    Estándares, RFCs, guías y recursos relevantes para esta arquitectura.

    ---
    Tipo de sistema: {system_type}
    Stack tecnológico: {tech_stack}
    Sector: {sector}
    Escala: {scale}
    Modelo de autorización: {authz_model}
    Normativa aplicable: {compliance}
    Tipos de usuarios: {user_types}
    Recursos a proteger: {resources}
    Requisitos especiales: {special_requirements}
"""

prompt = PromptTemplate(
    input_variables=[
        "system_type", "tech_stack", "sector", "scale",
        "authz_model", "compliance", "user_types",
        "resources", "special_requirements"
    ],
    template=template,
)


def load_LLM():
    llm = ChatOllama(model="mistral", temperature=0.2)
    return llm


# Configuración de página
st.set_page_config(
    page_title="Diseñador de Estrategias de Auth",
    page_icon="🔐"
)
st.header("🔐 Diseñador de Estrategias de Autenticación y Autorización")
st.caption(
    "Recibe una recomendación de arquitectura auth adaptada a tu sistema, "
    "con diagrama de flujo, análisis de riesgos y guía de implementación."
)

col1, col2 = st.columns(2)
with col1:
    st.markdown("OAuth2, JWT, SAML, RBAC, ABAC y más — adaptado a tu contexto.")
with col2:
    st.write("Desarrollado con IA local mediante [Ollama](https://ollama.com)")

st.warning(
    "⚠️ Toda la información se procesa localmente sin enviarla a "
    "servidores externos. Este análisis es orientativo y no sustituye "
    "una auditoría de seguridad profesional."
)


# Sección 1: Contexto del sistema
st.markdown("## 1. Contexto del sistema")

col1, col2 = st.columns(2)
with col1:
    system_type = st.selectbox(
        "Tipo de sistema",
        (
            "Aplicación web (SPA + API)",
            "API pública para terceros",
            "SaaS B2B multi-tenant",
            "Aplicación móvil + backend",
            "Microservicios internos",
            "IoT + backend",
            "Sistema híbrido (web + móvil + API)",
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
            "Administración pública",
            "Educación / EdTech",
            "Logística",
            "Media / Streaming",
            "IoT / Industria",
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
    authz_model = st.selectbox(
        "Modelo de autorización preferido",
        (
            "Sin preferencia (recomiéndame)",
            "RBAC (roles)",
            "ABAC (atributos)",
            "ReBAC (relaciones)",
            "ACL (listas de control)",
            "PBAC (políticas)",
        )
    )

tech_stack = st.text_input(
    "Stack tecnológico",
    placeholder="Ej: Python, FastAPI, PostgreSQL, React, AWS, Docker"
)


# Sección 2: Normativa y requisitos
st.markdown("## 2. Normativa y requisitos especiales")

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
            "NIST 800-63",
            "Ninguna específica",
        ),
        default=["GDPR"]
    )
with col2:
    special_requirements = st.multiselect(
        "Requisitos especiales",
        (
            "SSO empresarial (SAML / OIDC)",
            "Autenticación multifactor (MFA)",
            "Login social (Google, GitHub...)",
            "Autenticación biométrica",
            "Sesiones offline / sin conexión",
            "API Keys para integraciones",
            "Acceso temporal / invitados",
            "Auditoría completa de accesos",
            "Zero Trust networking",
            "Passkeys / WebAuthn",
        ),
        default=["Autenticación multifactor (MFA)"]
    )


# Sección 3: Usuarios y recursos
st.markdown("## 3. Usuarios y recursos a proteger")

user_types = st.text_area(
    "¿Qué tipos de usuarios tiene tu sistema?",
    placeholder="""Ej:
- Usuarios finales: clientes que acceden desde web y móvil
- Administradores: gestionan el sistema, ven todos los datos
- Gestores: acceso a datos de sus clientes asignados, no a los demás
- Integraciones externas: sistemas de terceros que consumen la API
- Usuarios invitados: acceso limitado sin registro""",
    height=130,
    key="user_types"
)

resources = st.text_area(
    "¿Qué recursos o datos necesitas proteger?",
    placeholder="""Ej:
- Datos personales de usuarios (nombre, email, dirección)
- Datos financieros (saldo, transacciones, tarjetas)
- Panel de administración completo
- API de pagos (solo sistemas autorizados)
- Reportes y analíticas (solo admins y gestores)
- Documentos privados de cada usuario""",
    height=130,
    key="resources"
)

# Contadores
if user_types:
    wc = len(user_types.split())
    st.caption(f"Tipos de usuario: {wc} / 200 palabras")
    if wc > 200:
        st.warning("Demasiado largo. Máximo 200 palabras.")
        st.stop()

if resources:
    wc = len(resources.split())
    st.caption(f"Recursos: {wc} / 200 palabras")
    if wc > 200:
        st.warning("Demasiado largo. Máximo 200 palabras.")
        st.stop()

# Validaciones
missing_fields = []
if not user_types:
    missing_fields.append("tipos de usuarios")
if not resources:
    missing_fields.append("recursos a proteger")
if not tech_stack:
    missing_fields.append("stack tecnológico")
if not compliance:
    missing_fields.append("normativa aplicable")

if missing_fields:
    st.info(
        f"Completa los siguientes campos para continuar: "
        f"{', '.join(missing_fields)}."
    )

# Salida
st.markdown("---")
st.markdown("### ✅ Estrategia de autenticación y autorización recomendada")

if st.button(
    "Diseñar estrategia de auth",
    type="primary",
    disabled=bool(missing_fields)
):
    with st.spinner("Diseñando tu arquitectura de autenticación y autorización..."):
        llm = load_LLM()

        prompt_formatted = prompt.format(
            system_type=system_type,
            tech_stack=tech_stack,
            sector=sector,
            scale=scale,
            authz_model=authz_model,
            compliance=", ".join(compliance),
            user_types=user_types,
            resources=resources,
            special_requirements=", ".join(special_requirements)
            if special_requirements
            else "Sin requisitos especiales adicionales.",
        )

        response = llm.invoke([HumanMessage(content=prompt_formatted)])
        result = response.content

    st.success("¡Estrategia generada!")
    st.markdown(result)

    safe_system = system_type.lower().replace(" ", "_")[:30]
    col1, col2 = st.columns(2)
    with col1:
        st.download_button(
            label="📥 Descargar estrategia (.md)",
            data=result,
            file_name=f"auth_strategy_{safe_system}.md",
            mime="text/markdown"
        )
    with col2:
        st.download_button(
            label="📄 Descargar estrategia (.txt)",
            data=result,
            file_name=f"auth_strategy_{safe_system}.txt",
            mime="text/plain"
        )