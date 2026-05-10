 ## 📊 Diagrama generado

```mermaid
C4Container
title Plataforma de gestión de préstamos personales online
Person(cliente, "Usuario Cliente", "Solicita préstamos y consulta estado desde SPA React")
Person(gestor_interno, "Gestor Interno", "Revisa solicitudes y aprueba o rechaza préstamos desde panel de administración React")
System_Boundary(api_gateway, "Nginx API Gateway") {
    Container(auth_service, "FastAPI Authentication", "Python", "Gestión de tokens JWT")
    Container(loans_service, "FastAPI Préstamos", "Python", "Ciclo de vida del préstamo")
    Container(payments_service, "FastAPI Pagos", "Python", "Gestión cuotas mensuales y cuadro de amortización")
}
Rel(cliente, api_gateway, "Solicita préstamos")
Rel(gestor_interno, api_gateway, "Revisa solicitudes")
Rel(api_gateway, auth_service, "Enruta a autenticación")
Rel(api_gateway, loans_service, "Enruta a préstamos")
Rel(api_gateway, payments_service, "Enruta a pagos")
System_Ext(aws_s3, "AWS S3", "Almacenamiento de documentos del cliente")
System_Ext(stripe, "Stripe", "Cobro con tarjeta")
System_Ext(sendgrid, "SendGrid", "Notificaciones transaccionales")
Rel(loans_service, aws_s3, "Guarda documentos del cliente")
Rel(payments_service, stripe, "Cobra con tarjeta")
Rel(loans_service, sendgrid, "Envía emails de aprobación y rechazo")
```

## 🧩 Elementos del diagrama
- **Personas**: Cliente, Gestor Interno
- **Sistemas**: API Gateway (Nginx), Auth Service (FastAPI), Loans Service (FastAPI), Payments Service (FastAPI), AWS S3, Stripe, SendGrid
- **Contenedores**: API Gateway (con FastAPI Authentication, FastAPI Préstamos y FastAPI Pagos)

## ⚠️ Supuestos y ambigüedades
- No se especificó el alojamiento de la SPA React. Se asume que está en AWS CloudFront.
- No se menciona ningún servicio para la integración con los documentos del cliente (DNI, nóminas). Se asume que es responsabilidad de AWS S3.
- No hay información sobre el almacenamiento de métricas de negocio en Grafana. Se asume que se obtienen desde PostgreSQL.

## 🔄 Variaciones sugeridas
1. Diagrama de secuencia para mostrar la interacción entre los actores y servicios en orden temporal.
2. Diagrama de clases para mostrar la estructura de las entidades involucradas (usuario, préstamo, pago).
3. Diagrama de estado para mostrar el ciclo de vida del préstamo.

## 🛠️ Cómo renderizar este diagrama
Para renderizar el diagrama en Mermaid Live, copia y pegue el código en la sección de Markdown. Para otros editores como VS Code, Notion o Confluence, puede utilizar extensiones para mostrar el diagrama directamente en el editor. También puede renderizar el diagrama online en [PlantUML Online](https://plantuml.com/).