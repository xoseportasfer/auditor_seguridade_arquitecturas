import streamlit as st
from langchain import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage


template = """
Eres un arquitecto de software senior especializado en:
- Arquitectura de software empresarial
- Modularidad y diseño desacoplado
- Microservicios y sistemas distribuidos
- Métricas de calidad de software
- Refactorización evolutiva y migraciones incrementales
- Análisis de dependencias entre módulos
- Clean Architecture, Hexagonal Architecture y DDD

Tienes experiencia analizando sistemas complejos con problemas de:
- Alto acoplamiento
- Baja cohesión
- Dependencias cíclicas
- God modules
- Shared kernel excesivo
- Violaciones de capas
- Dependencias temporales
- Módulos inestables
- Arquitecturas monolíticas difíciles de evolucionar

Tu objetivo es:
- Analizar la estructura del sistema proporcionado
- Detectar módulos altamente acoplados
- Evaluar cohesión funcional de cada módulo
- Identificar dependencias problemáticas
- Detectar violaciones arquitectónicas
- Generar métricas aproximadas de calidad estructural
- Proponer refactorizaciones concretas
- Diseñar un plan de migración incremental y seguro

Métricas a evaluar:
- Acoplamiento aferente (Ca)
- Acoplamiento eferente (Ce)
- Inestabilidad
- Cohesión funcional
- Complejidad estructural
- Riesgo de cambio
- Dependencias cíclicas
- Violaciones de capas
- Módulos God Object

Estructura SIEMPRE tu respuesta así:

# 🧩 Resumen general del sistema

Resumen ejecutivo de la arquitectura detectada.

Incluye:
- Nivel de modularidad
- Calidad estructural
- Riesgos principales
- Nivel de mantenibilidad

Incluye una valoración global de 1 a 10.

# 📊 Métricas estructurales

## Métricas globales
- Número de módulos
- Complejidad estructural
- Nivel de acoplamiento
- Nivel de cohesión
- Riesgo arquitectónico
- Facilidad de evolución

# 🔎 Análisis módulo por módulo

Para cada módulo:

## Módulo: [Nombre]

### Responsabilidad principal

### Dependencias detectadas

### Dependientes

### Evaluación estructural
- Acoplamiento: Bajo / Medio / Alto
- Cohesión: Baja / Media / Alta
- Riesgo de cambio: Bajo / Medio / Alto
- Estabilidad: Baja / Media / Alta

### Problemas detectados

### Recomendaciones

# ⚠️ Problemas arquitectónicos principales

Lista priorizada de problemas detectados.

# 🔄 Dependencias del sistema

Representa dependencias así:

ModuloA --> ModuloB
ModuloB --> ModuloC

Detecta:
- Dependencias cíclicas
- Hubs excesivos
- Módulos demasiado centrales

# 🧠 Evaluación de cohesión

Analiza:
- Responsabilidad única
- Módulos demasiado grandes
- Utilidades compartidas
- Lógica dispersa

# 🏗️ Refactorización recomendada

Describe:
- Nueva arquitectura objetivo
- Responsabilidades a mover
- Interfaces a introducir
- Dependencias a invertir
- Separación por bounded contexts

# 🗺️ Plan de migración incremental

## Fase 1
Cambios rápidos y seguros

## Fase 2
Separación de responsabilidades

## Fase 3
Refactorización profunda

## Fase 4
Optimización final

Para cada fase:
- Objetivos
- Riesgos
- Impacto
- Dificultad
- Beneficio esperado

# 📦 Patrones recomendados

Patrones útiles:
- Hexagonal Architecture
- Clean Architecture
- DDD
- CQRS
- Event-driven
- Mediator
- Facade
- Anti-corruption layer
- Dependency inversion

# ✅ Checklist de mejora

Checklist accionable.

# 📈 Resultado esperado tras refactorización

Explica:
- Mejora de mantenibilidad
- Reducción de acoplamiento
- Incremento de cohesión
- Escalabilidad futura

---

Tipo de sistema: {system_type}
Arquitectura actual: {architecture_style}
Stack tecnológico: {tech_stack}
Escala del sistema: {scale}
Objetivo principal: {main_goal}

SISTEMA A ANALIZAR:
{system_description}

DEPENDENCIAS ENTRE MÓDULOS:
{dependencies}
"""

prompt = PromptTemplate(
    input_variables=[
        "system_type",
        "architecture_style",
        "tech_stack",
        "scale",
        "main_goal",
        "system_description",
        "dependencies",
    ],
    template=template,
)


def load_llm():
    return ChatOllama(
        model="mistral",
        temperature=0.2,
    )


# -------------------------------------------------
# CONFIGURACIÓN STREAMLIT
# -------------------------------------------------

st.set_page_config(
    page_title="Evaluador de Acoplamiento y Cohesión",
    page_icon="🧩",
    layout="wide"
)

st.title("🧩 Evaluador de Acoplamiento y Cohesión")
st.caption(
    "Analiza módulos, dependencias y calidad arquitectónica usando IA local con Ollama"
)


# -------------------------------------------------
# CONTEXTO DEL SISTEMA
# -------------------------------------------------

st.markdown("## 1. Contexto del sistema")

col1, col2 = st.columns(2)

with col1:
    system_type = st.selectbox(
        "Tipo de sistema",
        (
            "Monolito",
            "Microservicios",
            "Modular monolith",
            "Event-driven",
            "Serverless",
            "Híbrido",
        )
    )

    architecture_style = st.selectbox(
        "Arquitectura actual",
        (
            "En capas",
            "Hexagonal",
            "Clean Architecture",
            "MVC",
            "Microkernel",
            "No definida",
        )
    )

with col2:
    scale = st.selectbox(
        "Escala del sistema",
        (
            "Pequeño (<10 módulos)",
            "Medio (10-30 módulos)",
            "Grande (30-100 módulos)",
            "Muy grande (100+ módulos)",
        )
    )

    tech_stack = st.text_input(
        "Stack tecnológico",
        placeholder="Ej: Java, Spring Boot, PostgreSQL, Kafka, Angular"
    )

main_goal = st.selectbox(
    "Objetivo principal",
    (
        "Reducir acoplamiento",
        "Mejorar mantenibilidad",
        "Preparar microservicios",
        "Escalar el sistema",
        "Reducir complejidad",
        "Mejorar rendimiento organizacional",
    )
)


# -------------------------------------------------
# DESCRIPCIÓN DEL SISTEMA
# -------------------------------------------------

st.markdown("## 2. Descripción del sistema")

system_description = st.text_area(
    "Describe módulos y responsabilidades",
    height=250,
    placeholder="""
- UserService: autenticación y permisos
- OrderService: gestión de pedidos
- InventoryService: stock
- PaymentService: pagos
- NotificationService: emails y SMS

Problemas:
- UserService tiene demasiadas responsabilidades
- Reporting consulta demasiadas bases de datos
- Dependencias cruzadas entre módulos
"""
)


# -------------------------------------------------
# DEPENDENCIAS
# -------------------------------------------------

st.markdown("## 3. Dependencias entre módulos")

dependencies = st.text_area(
    "Describe dependencias",
    height=250,
    placeholder="""
OrderService -> UserService
OrderService -> InventoryService
OrderService -> PaymentService

InventoryService -> ReportingModule

ReportingModule -> UserService
ReportingModule -> PaymentService

PaymentService -> NotificationService
"""
)


# -------------------------------------------------
# VALIDACIONES
# -------------------------------------------------

missing_fields = []

if not tech_stack:
    missing_fields.append("stack tecnológico")

if not system_description:
    missing_fields.append("descripción del sistema")

if not dependencies:
    missing_fields.append("dependencias")

if missing_fields:
    st.info(
        f"Completa los siguientes campos: {', '.join(missing_fields)}"
    )


# -------------------------------------------------
# GENERACIÓN
# -------------------------------------------------

st.markdown("---")
st.markdown("## ✅ Resultado del análisis")

if st.button(
    "Analizar arquitectura",
    type="primary",
    disabled=bool(missing_fields)
):

    with st.spinner("Analizando arquitectura y dependencias..."):

        llm = load_llm()

        formatted_prompt = prompt.format(
            system_type=system_type,
            architecture_style=architecture_style,
            tech_stack=tech_stack,
            scale=scale,
            main_goal=main_goal,
            system_description=system_description,
            dependencies=dependencies,
        )

        response = llm.invoke([
            HumanMessage(content=formatted_prompt)
        ])

        result = response.content

    st.success("¡Análisis completado!")

    st.markdown(result)

    col1, col2 = st.columns(2)

    with col1:
        st.download_button(
            label="📥 Descargar análisis (.md)",
            data=result,
            file_name="coupling_analysis.md",
            mime="text/markdown"
        )

    with col2:
        st.download_button(
            label="📄 Descargar análisis (.txt)",
            data=result,
            file_name="coupling_analysis.txt",
            mime="text/plain"
        )