 ## 📋 ADR-0001: Migración de monolito a microservicios

**Fecha:** 09/05/2026
**Estado:** Propuesto
**Deciders:** CTO, Tech Lead Backend, Arquitecto Software
**Categoría:** Patrón de arquitectura

---

## 1. 🎯 Contexto y problema
Descripción clara del problema técnico que motiva esta decisión. Incluye las restricciones del sistema, requisitos no funcionales relevantes y por qué esta decisión es importante ahora.

Actualmente tenemos una aplicación monolítica desarrollada en Spring Boot que gestiona catálogo, pedidos, pagos y usuarios. El sistema funciona correctamente, pero los despliegues son lentos y cualquier cambio pequeño obliga a desplegar toda la aplicación. Durante campañas de alta carga como Black Friday aparecen problemas de rendimiento y escalabilidad. El equipo está considerando migrar gradualmente hacia microservicios para mejorar la escalabilidad, reducir tiempos de despliegue y permitir mayor autonomía entre equipos. Sin embargo, existe preocupación por la complejidad operativa, el coste de infraestructura y la observabilidad distribuida.

## 2. 🎛️ Factores de decisión
Lista de criterios con los que se evaluarán las opciones, ordenados por importancia para este contexto concreto. Incluye factores técnicos, operacionales, económicos y de equipo.

- Tiempo de despliegue
- Rendimiento y escalabilidad
- Complejidad operativa
- Coste de infraestructura
- Observabilidad distribuida
- Autonomía entre equipos
- Downtime máximo permitido (5 minutos)
- Capacidad para escalar campañas de Black Friday
- Requisitos de DevOps

## 3. 🔄 Opciones consideradas
Para cada opción proporcionada y cualquier alternativa relevante no mencionada:

### Opción 1: Mantener el monolito modular y optimizar despliegues
- **Descripción:** Optimización de despliegues en el monolito actual, utilizando técnicas como split de módulos, optimización de paquetes y otras prácticas.
- **Pros:** Menor complejidad operativa, menor coste de infraestructura, mayor facilidad para DevOps.
- **Contras:** Limitaciones en la escalabilidad y rendimiento durante campañas de alta carga como Black Friday.
- **Coste de adopción:** Bajo
- **Riesgo:** Medio (Puede no ser suficiente para manejar cargas de trabajo altas)
- **Casos de uso ideales:** Cuándo se necesita una solución rápida y económica, pero con limitaciones en la escalabilidad.

### Opción 2: Migrar progresivamente a microservicios con Spring Cloud
- **Descripción:** Gradual migración de los módulos del monolito hacia microservicios utilizando Spring Cloud como base.
- **Pros:** Mejor escalabilidad y rendimiento, mayor autonomía entre equipos, mejor capacidad para manejar cargas de trabajo altas.
- **Contras:** Mayor complejidad operativa, mayor coste de infraestructura, mayor requisito de DevOps.
- **Coste de adopción:** Medio
- **Riesgo:** Alto (Puede ser complicado y costoso)
- **Casos de uso ideales:** Cuándo se necesita una solución escalable y flexible que permita manejar cargas de trabajo altas.

### Opción 3: Arquitectura hexagonal dentro del monolito
- **Descripción:** Refactorización del monolito actual utilizando la arquitectura hexagonal, lo que permite separar los módulos en capas y mejorar la modularidad.
- **Pros:** Mejor modularidad, mayor facilidad para mantener el código, menor complejidad operativa.
- **Contras:** Limitaciones en la escalabilidad y rendimiento durante campañas de alta carga como Black Friday.
- **Coste de adopción:** Medio
- **Riesgo:** Medio (Puede no ser suficiente para manejar cargas de trabajo altas)
- **Casos de uso ideales:** Cuándo se necesita una solución que permita mejorar la modularidad y mantenibilidad del código, pero con limitaciones en la escalabilidad.

### Opción 4: Separar únicamente pagos y catálogo como microservicios
- **Descripción:** Separación de los módulos de pagos y catálogo como microservicios independientes del monolito actual.
- **Pros:** Mejor escalabilidad y rendimiento para las áreas críticas, mayor autonomía entre equipos.
- **Contras:** Mayor complejidad operativa, mayor coste de infraestructura, mayor requisito de DevOps.
- **Coste de adopción:** Medio
- **Riesgo:** Alto (Puede ser complicado y costoso)
- **Casos de uso ideales:** Cuándo se necesita una solución escalable y flexible que permita manejar cargas de trabajo altas en las áreas críticas.

### Opción 5: Utilizar Kubernetes + service mesh con Istio desde el inicio
- **Descripción:** Migración completa hacia microservicios utilizando Kubernetes como orquestador y Istio como service mesh para mejorar la observabilidad distribuida.
- **Pros:** Mejor escalabilidad y rendimiento, mayor autonomía entre equipos, mejor capacidad para manejar cargas de trabajo altas, mejor observabilidad distribuida.
- **Contras:** Mayor complejidad operativa, mayor coste de infraestructura, mayor requisito de DevOps.
- **Coste de adopción:** Alto
- **Riesgo:** Alto (Puede ser complicado y costoso)
- **Casos de uso ideales:** Cuándo se necesita una solución escalable y flexible que permita manejar cargas de trabajo altas, con una buena observabilidad distribuida.

## 4. ✅ Decisión recomendada
Opción recomendada con justificación detallada basada en los factores de decisión y el contexto específico del equipo Senior en el sector E-commerce / Retail.

Recomendamos migrar progresivamente a microservicios utilizando Spring Cloud, ya que ofrece mejores ventajas en escalabilidad y rendimiento durante campañas de alta carga como Black Friday, además de mayor autonomía entre equipos. Aunque requiera una mayor complejidad operativa y un mayor coste de infraestructura, estas desventajas pueden ser compensadas por los beneficios a largo plazo que ofrece esta opción.

## 5. 📊 Matriz de trade-offs
Tabla comparativa de todas las opciones contra los factores de decisión más importantes, con puntuación de 1-5 para cada combinación.

| Factor | Opción 1 | Opción 2 | Opción 3 | Opción 4 | Opción 5 |
|---|---|---|---|---|---|
| Tiempo de despliegue | 5 | 3 | 3 | 3 | 4 |
| Rendimiento y escalabilidad | 2 | 5 | 3 | 5 | 5 |
| Complejidad operativa | 1 | 4 | 3 | 4 | 5 |
| Coste de infraestructura | 1 | 3 | 3 | 4 | 5 |
| Observabilidad distribuida | 2 | 4 | 2 | 4 | 5 |
| Autonomía entre equipos | 2 | 5 | 3 | 5 | 5 |
| Downtime máximo permitido (5 minutos) | 5 | 3 | 3 | 3 | 3 |
| Capacidad para escalar campañas de Black Friday | 2 | 5 | 3 | 5 | 5 |
| Requisitos de DevOps | 1 | 4 | 3 | 4 | 5 |

## 6. 🔮 Consecuencias
### A corto plazo (0-3 meses)
Impacto inmediato de implementar la decisión recomendada.

- Mayor complejidad operativa y coste de infraestructura debido a la migración a microservicios.
- Menor tiempo de despliegue en el monolito actual.

### A medio plazo (3-12 meses)
Cómo afectará al desarrollo del sistema y al equipo en el próximo año.

- Mejor escalabilidad y rendimiento durante campañas de alta carga como Black Friday.
- Mayor autonomía entre equipos, lo que permitirá una mejor organización del trabajo.
- Mayor complejidad operativa debido a la gestión de varios microservicios.

### A largo plazo (más de 12 meses)
Impacto en el sistema y el equipo a largo plazo.

- Mejor capacidad para manejar cargas de trabajo altas, lo que permitirá una mejor experiencia del usuario.
- Mayor coste de infraestructura debido a la migración a microservicios.
- Mayor facilidad para mantener el código y mejor modularidad gracias a la arquitectura hexagonal.

## 7. 🛠️ Acciones a realizar
Acciones específicas que deben realizarse para implementar la decisión recomendada.

- Realizar una evaluación detallada del monolito actual y identificar los módulos que pueden ser separados en microservicios.
- Establecer un plan de migración gradual hacia microservicios utilizando Spring Cloud como base.
- Implementar la arquitectura hexagonal para mejorar la modularidad y mantenibilidad del código.
- Realizar una evaluación detallada de la infraestructura necesaria para soportar los microservicios.
- Establecer un plan de capacitación para el equipo de DevOps para que pueda manejar la complejidad operativa de los microservicios.