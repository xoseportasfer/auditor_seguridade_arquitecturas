import streamlit as st
from langchain import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage


template = """
    Eres un experto en arquitecturas de sistemas distribuidos, mensajería
    asíncrona y event-driven architecture con más de 15 años de experiencia
    diseñando sistemas de alta disponibilidad y alto rendimiento en producción.

    Tienes profundo conocimiento de:
    - Patrones: pub/sub, event sourcing, CQRS, saga, outbox pattern,
      inbox pattern, choreography vs orchestration, competing consumers,
      dead letter queue, event streaming vs event queuing
    - Herramientas: Apache Kafka, RabbitMQ, AWS SQS/SNS/EventBridge,
      Google Pub/Sub, Azure Service Bus, NATS, Redis Streams, Celery
    - Garantías: at-most-once, at-least-once, exactly-once
    - Conceptos: idempotencia, orden de mensajes, particionado,
      consumer groups, backpressure, schema registry, event schema evolution

    Tu objetivo es:
    - Analizar el sistema y los flujos de datos descritos
    - Recomendar la arquitectura de mensajería más adecuada al contexto
    - Evaluar patrones y herramientas con pros, contras y puntuación
    - Generar un diagrama de flujo Mermaid de la arquitectura recomendada
    - Diseñar los eventos principales con su estructura de payload
    - Analizar garantías de entrega, orden e idempotencia
    - Proporcionar guía de implementación adaptada al stack tecnológico
    - Identificar riesgos operacionales y cómo mitigarlos

    Consideraciones por patrón de mensajería:

    - Pub/Sub simple: desacoplamiento básico entre productor y consumidor.
      Ideal para notificaciones, logs, métricas. Sin estado, sin orden
      garantizado. Herramientas: RabbitMQ fanout, SNS, Google Pub/Sub.

    - Event Streaming: log inmutable de eventos ordenados y persistentes.
      Ideal para audit trail, replay, múltiples consumidores independientes.
      Herramientas: Kafka, Kinesis, Redis Streams.

    - Event Sourcing: el estado del sistema se deriva de la secuencia de
      eventos. Ideal para dominios complejos con historial completo.
      Alta complejidad. Requiere CQRS para queries eficientes.

    - CQRS: separación de modelos de lectura y escritura. Ideal cuando
      los patrones de lectura y escritura son muy diferentes. Puede
      implementarse sin event sourcing.

    - Saga Pattern: gestión de transacciones distribuidas sin two-phase
      commit. Choreography (eventos) vs Orchestration (orquestador central).
      Ideal para procesos de negocio que cruzan múltiples servicios.

    - Outbox Pattern: garantiza consistencia entre base de datos y broker
      sin transacciones distribuidas. Esencial para at-least-once delivery
      fiable en microservicios.

    Consideraciones por herramienta:
    - Kafka: alto throughput, orden por partición, retención configurable,
      replay, consumer groups. Complejidad operacional alta. Ideal para
      streaming, audit log, event sourcing.
    - RabbitMQ: routing flexible, múltiples patrones de exchange, DLQ nativo,
      baja latencia. Ideal para task queues, RPC, pub/sub simple.
    - AWS SQS/SNS: serverless, escalado automático, bajo mantenimiento.
      SQS para queues, SNS para fan-out. Sin replay nativo en SQS.
    - Redis Streams: baja latencia, consumer groups, persistencia limitada.
      Ideal para sistemas que ya usan Redis y necesitan streaming ligero.
    - NATS: ultra baja latencia, simple, JetStream para persistencia.
      Ideal para IoT, microservicios de baja latencia.

    Estructura tu respuesta SIEMPRE así:

    ## 📨 Resumen de la arquitectura recomendada
    Párrafo de 3-4 líneas con el patrón y herramienta recomendados
    y la justificación principal basada en el contexto descrito.

    ## 📊 Evaluación de patrones

    Para cada patrón relevante al contexto:

    ### Patrón N: [Nombre]
    - **Descripción**: Cómo resuelve el problema en este contexto
    - **Pros**: Ventajas concretas para este sistema
    - **Contras**: Desventajas y complejidad añadida
    - **Complejidad de implementación**: Baja / Media / Alta
    - **Complejidad operacional**: Baja / Media / Alta
    - **Puntuación para este caso**: X/10

    ## 🛠️ Evaluación de herramientas

    Para cada herramienta relevante al contexto:

    ### Herramienta N: [Nombre]
    - **Por qué encaja**: Razones específicas para este sistema
    - **Por qué no encaja**: Limitaciones en este contexto
    - **Coste operacional**: Bajo / Medio / Alto
    - **Curva de aprendizaje**: Baja / Media / Alta
    - **Puntuación para este caso**: X/10

    ## ✅ Arquitectura recomendada en detalle

    Descripción completa de la arquitectura recomendada:
    - Patrón principal y patrones complementarios
    - Herramienta principal y justificación
    - Topología de topics/queues/exchanges recomendada
    - Estrategia de particionado o routing si aplica
    - Gestión de errores y dead letter queues
    - Estrategia de retry y backoff exponencial

    ## 🔄 Diagrama de flujo (Mermaid)

    Diagrama en formato Mermaid de la arquitectura de mensajería
    recomendada, mostrando productores, broker, consumidores,
    DLQ y flujos de error.

```mermaid
    flowchart TD
      [diagrama completo aquí]
```

    ## 📋 Diseño de eventos principales

    Para cada evento principal identificado en el sistema:

    ### Evento: [NombreEvento]
    - **Tipo**: Domain event / Integration event / Command
    - **Productor**: Qué servicio o componente lo emite
    - **Consumidores**: Qué servicios lo consumen y qué hacen
    - **Payload sugerido**:
```json
    {{
      "event_id": "uuid",
      "event_type": "NombreEvento",
      "timestamp": "ISO8601",
      "version": "1.0",
      "payload": {{}}
    }}
```
    - **Consideraciones de schema evolution**: cómo evolucionar
      este evento sin romper consumidores existentes

    ## 🔒 Garantías de entrega y consistencia

    ### Garantía de entrega
    Análisis de qué garantía aplica (at-most-once / at-least-once /
    exactly-once) y cómo conseguirla con la herramienta recomendada.

    ### Orden de mensajes
    Si el orden es necesario, cómo garantizarlo sin sacrificar
    rendimiento. Si no es necesario, justificación.

    ### Idempotencia
    Estrategia concreta de idempotencia para los consumidores
    de este sistema, con ejemplo de implementación.

    ### Outbox Pattern
    Si aplica, cuándo y cómo implementarlo en este contexto concreto.

    ## ⚠️ Riesgos operacionales y mitigaciones

    Lista de riesgos específicos de la arquitectura recomendada:
    - **Riesgo**: Descripción concreta
    - **Probabilidad**: Alta / Media / Baja
    - **Impacto**: Alto / Medio / Bajo
    - **Mitigación**: Cómo protegerse

    ## 🔧 Guía de implementación

    Pasos concretos para implementar en {tech_stack}:

    ### Fase 1: Infraestructura (semana 1-2)
    ### Fase 2: Productores (semana 2-3)
    ### Fase 3: Consumidores (semana 3-4)
    ### Fase 4: Observabilidad y operaciones (semana 4-6)

    Para cada fase: qué implementar, librerías recomendadas
    para {tech_stack} y criterios de validación.

    ## 📦 Stack de implementación recomendado
    Librerías, herramientas y servicios específicos para {tech_stack}
    con alternativas y justificación de cada elección.

    ## ✅ Checklist pre-producción
    Lista de verificación antes de desplegar en producción,
    organizada por categoría: broker, productores, consumidores,
    monitorización y operaciones.

    ---
    Tipo de sistema: {system_type}
    Stack tecnológico: {tech_stack}
    Sector: {sector}
    Escala: {scale}
    Patrón preferido: {preferred_pattern}
    Herramienta preferida: {preferred_tool}
    Requisitos de consistencia: {consistency_requirements}
    Flujos de datos: {data_flows}
    Requisitos especiales: {special_requirements}

    SISTEMA Y FLUJOS A DISEÑAR:
    {system_description}
"""

prompt = PromptTemplate(
    input_variables=[
        "system_type", "tech_stack", "sector", "scale",
        "preferred_pattern", "preferred_tool",
        "consistency_requirements", "data_flows",
        "special_requirements", "system_description"
    ],
    template=template,
)


def load_LLM():
    llm = ChatOllama(model="mistral", temperature=0.2)
    return llm


# Configuración de página
st.set_page_config(
    page_title="Diseñador de Sistemas de Mensajería y Eventos",
    page_icon="📨"
)
st.header("📨 Diseñador de Sistemas de Mensajería y Eventos con IA")
st.caption(
    "Recibe una recomendación de arquitectura event-driven adaptada "
    "a tu sistema, con diagrama Mermaid, diseño de eventos y guía "
    "de implementación."
)

col1, col2 = st.columns(2)
with col1:
    st.markdown("Pub/sub, event sourcing, CQRS, saga pattern — adaptado a tu contexto.")
with col2:
    st.write("Desarrollado con IA local mediante [Ollama](https://ollama.com)")


# Sección 1: Contexto del sistema
st.markdown("## 1. Contexto del sistema")

col1, col2 = st.columns(2)
with col1:
    system_type = st.selectbox(
        "Tipo de sistema",
        (
            "Microservicios",
            "Monolito en descomposición",
            "Serverless / Functions",
            "Sistema híbrido (sync + async)",
            "IoT + backend",
            "Data pipeline / ETL",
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
            "Media / Streaming",
            "IoT / Industria",
            "Educación / EdTech",
            "Otro",
        )
    )
with col2:
    scale = st.selectbox(
        "Escala del sistema",
        (
            "MVP / Prototipo (< 100 eventos/día)",
            "Early stage (100 - 100K eventos/día)",
            "Crecimiento (100K - 10M eventos/día)",
            "Alta escala (10M+ eventos/día)",
        )
    )
    tech_stack = st.text_input(
        "Stack tecnológico",
        placeholder="Ej: Python, FastAPI, PostgreSQL, Docker, AWS"
    )


# Sección 2: Preferencias técnicas
st.markdown("## 2. Preferencias técnicas")

col1, col2 = st.columns(2)
with col1:
    preferred_pattern = st.selectbox(
        "¿Tienes preferencia por algún patrón?",
        (
            "Sin preferencia (recomiéndame)",
            "Pub/Sub simple",
            "Event Streaming",
            "Event Sourcing",
            "CQRS",
            "Saga Pattern",
            "Outbox Pattern",
        )
    )
    preferred_tool = st.selectbox(
        "¿Tienes preferencia por alguna herramienta?",
        (
            "Sin preferencia (recomiéndame)",
            "Apache Kafka",
            "RabbitMQ",
            "AWS SQS / SNS / EventBridge",
            "Google Pub/Sub",
            "Azure Service Bus",
            "Redis Streams",
            "NATS / JetStream",
            "Celery + Redis/RabbitMQ",
        )
    )
with col2:
    consistency_requirements = st.selectbox(
        "Requisitos de consistencia",
        (
            "Eventual consistency (aceptable)",
            "Strong consistency (necesaria)",
            "Causal consistency (orden entre eventos relacionados)",
            "No lo tengo claro (recomiéndame)",
        )
    )
    special_requirements = st.multiselect(
        "Requisitos especiales",
        (
            "Replay de eventos (reprocessing)",
            "Audit trail completo",
            "Exactamente una vez (exactly-once)",
            "Orden estricto de mensajes",
            "Baja latencia (< 10ms)",
            "Alto throughput (> 1M msg/s)",
            "Schema evolution sin downtime",
            "Multi-región / geo-distribuido",
            "Presupuesto limitado (managed services)",
        ),
        default=[]
    )


# Sección 3: Flujos de datos
st.markdown("## 3. Flujos de datos y sistema")

data_flows = st.text_area(
    "¿Qué flujos de datos necesitas gestionar entre componentes?",
    placeholder="""Ej:
- Cuando se crea un pedido → notificar a inventario, pagos y logística
- Cuando el pago falla → notificar al usuario y liberar el stock reservado
- Cada vez que cambia el estado de un pedido → actualizar el historial
- Sincronizar el catálogo de productos con el motor de búsqueda cada hora
- Enviar métricas de uso al sistema de analíticas en tiempo real""",
    height=140,
    key="data_flows"
)

system_description = st.text_area(
    "Describe tu sistema y el problema que quieres resolver con mensajería",
    placeholder="""Ej:
Tenemos un e-commerce con 5 microservicios: pedidos, pagos, inventario,
notificaciones y logística. Actualmente se comunican de forma síncrona
mediante REST, lo que provoca fallos en cascada cuando un servicio cae.
Necesitamos desacoplarlos para que un fallo en notificaciones no afecte
al proceso de compra. El proceso de checkout debe garantizar que el
inventario se reserve y el pago se procese aunque el servicio de
notificaciones esté caído. Manejamos unas 50.000 órdenes al día
con picos de 5x en campañas.""",
    height=180,
    key="system_description"
)

# Contadores
if data_flows:
    wc = len(data_flows.split())
    st.caption(f"Flujos de datos: {wc} / 200 palabras")
    if wc > 200:
        st.warning("Demasiado largo. Máximo 200 palabras.")
        st.stop()

if system_description:
    wc = len(system_description.split())
    st.caption(f"Descripción del sistema: {wc} / 300 palabras")
    if wc > 300:
        st.warning("Demasiado largo. Máximo 300 palabras.")
        st.stop()

# Validaciones
missing_fields = []
if not system_description:
    missing_fields.append("descripción del sistema")
if not data_flows:
    missing_fields.append("flujos de datos")
if not tech_stack:
    missing_fields.append("stack tecnológico")

if missing_fields:
    st.info(
        f"Completa los siguientes campos para continuar: "
        f"{', '.join(missing_fields)}."
    )

# Salida
st.markdown("---")
st.markdown("### ✅ Arquitectura de mensajería recomendada")

if st.button(
    "Diseñar arquitectura de mensajería",
    type="primary",
    disabled=bool(missing_fields)
):
    with st.spinner("Analizando flujos y diseñando arquitectura de mensajería..."):
        llm = load_LLM()

        prompt_formatted = prompt.format(
            system_type=system_type,
            tech_stack=tech_stack,
            sector=sector,
            scale=scale,
            preferred_pattern=preferred_pattern,
            preferred_tool=preferred_tool,
            consistency_requirements=consistency_requirements,
            data_flows=data_flows,
            special_requirements=", ".join(special_requirements)
            if special_requirements
            else "Sin requisitos especiales adicionales.",
            system_description=system_description,
        )

        response = llm.invoke([HumanMessage(content=prompt_formatted)])
        result = response.content

    st.success("¡Arquitectura diseñada!")
    st.markdown(result)

    safe_system = system_type.lower().replace(" ", "_")[:30]
    col1, col2 = st.columns(2)
    with col1:
        st.download_button(
            label="📥 Descargar arquitectura (.md)",
            data=result,
            file_name=f"messaging_architecture_{safe_system}.md",
            mime="text/markdown"
        )
    with col2:
        st.download_button(
            label="📄 Descargar arquitectura (.txt)",
            data=result,
            file_name=f"messaging_architecture_{safe_system}.txt",
            mime="text/plain"
        )