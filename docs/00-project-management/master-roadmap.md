# Deseret Edu — Plan maestro del proyecto

**Versión:** 1.0  
**Fecha de actualización:** 26 de noviembre de 2026  
**Estado:** Borrador para revisión

## 1. Propósito

Este documento establece el plan general de análisis, diseño, desarrollo y puesta en funcionamiento de Deseret Edu.

El proyecto se desarrollará inicialmente para un colegio específico de menos de 100 estudiantes, que actualmente ofrece primaria y ciclo básico, y que contempla incorporar preprimaria en el futuro.

El objetivo es construir un sistema de gestión escolar modular, mantenible y adaptado a los procesos reales de la institución.

## 2. Alcance y enfoque

### Institución objetivo

- Menos de 100 estudiantes.
- Niveles actuales: primaria y ciclo básico.
- Nivel futuro: preprimaria.
- Contexto curricular: Currículo Nacional Base de Guatemala, con adaptaciones propias del colegio.

### Principios de desarrollo

1. Resolver primero las necesidades reales del colegio.
2. Comprender el negocio antes de diseñar soluciones técnicas.
3. Mantener una organización modular.
4. Evitar complejidad innecesaria y sobreingeniería.
5. Preservar la integridad e historial de la información.
6. Diseñar considerando el crecimiento académico de la institución.
7. Documentar y justificar las decisiones importantes.
8. Implementar progresivamente y validar con usuarios reales.

El proyecto no contempla actualmente desarrollar una plataforma SaaS ni implementar multi-tenancy.

## 3. Roadmap general

### Fase 01 — Descubrimiento del problema

**Estado:** Completada.

Entregable:

- `deseret-edu-problem-discovery.md`

### Fase 02 — Visión del producto

**Estado:** Completada, requiere alineación con el nuevo alcance institucional.

Entregable:

- `deseret-edu-vision.md`

### Fase 03 — Definición del MVP

**Estado:** Completada como primera propuesta; pendiente de revisión.

Entregable:

- `03-mvp-definition.md`

La definición existente fue elaborada para un producto dirigido a varios colegios. Debe revisarse para ajustarla a la institución objetivo, sus procesos y prioridades reales.

### Fase 04 — Análisis del negocio

**Estado:** En curso.

Objetivo: comprender cómo funciona el colegio y documentar sus procesos, actores, reglas y excepciones.

Actividades:

1. Estructura académica.
2. Calendario y ciclos escolares.
3. Proceso de admisión, inscripción y matrícula.
4. Expediente e historial del estudiante.
5. Promoción, continuidad y retiro.
6. Procesos financieros y cobros.
7. Procesos de asistencia.
8. Procesos de evaluación y calificaciones.
9. Generación y entrega de boletas.
10. Gestión de documentos y reportes institucionales.

Entregables:

- Documentación de procesos.
- Reglas de negocio.
- Glosario inicial.
- Registro de excepciones y preguntas abiertas.

### Fase 05 — Modelado del dominio

**Estado:** Pendiente.

Objetivo: representar los conceptos y reglas principales del negocio utilizando DDD pragmático.

Actividades:

- Identificación de subdominios.
- Identificación de límites y responsabilidades.
- Lenguaje ubicuo.
- Entidades y objetos de valor.
- Agregados e invariantes.
- Relaciones entre conceptos.
- Eventos de dominio relevantes.
- Casos de uso principales.

Entregables:

- `04-domain-model.md`
- `domain-glossary.md`
- `business-rules.md`

### Fase 06 — Diseño modular de la solución

**Estado:** Pendiente.

Objetivo: definir las responsabilidades y límites de los módulos de Deseret Edu.

Se evaluará una organización modular que evite dependencias innecesarias.

### Fase 07 — Especificación funcional

**Estado:** Pendiente.

Objetivo: convertir las necesidades y reglas del negocio en requisitos funcionales verificables.

Entregables:

- Requisitos funcionales.
- Historias de usuario.
- Casos de uso.
- Criterios de aceptación.
- Requisitos no funcionales.

### Fase 08 — UX/UI

**Estado:** Pendiente.

Objetivo: diseñar la experiencia de uso según los roles y procesos del colegio.

Entregables:

- Mapa de navegación.
- Flujos de usuario.
- Wireframes.
- Prototipos.
- Diseño visual inicial.

### Fase 09 — Arquitectura técnica

**Estado:** Pendiente.

Objetivo: seleccionar y justificar las tecnologías y el estilo arquitectónico.

Enfoques candidatos, todavía no aprobados:

- Monolito modular.
- DDD pragmático.
- Clean Architecture selectiva.
- Desarrollo mediante Vertical Slices.

### Fase 10 — Diseño de datos

**Estado:** Pendiente.

Objetivo: definir la estructura de persistencia, integridad, relaciones, restricciones y conservación de información.

### Fase 11 — Preparación de ingeniería

**Estado:** Pendiente.

Actividades:

- Preparación del repositorio.
- Convenciones de desarrollo.
- Entornos.
- Automatización.
- Estrategia de pruebas.
- Gestión de configuración.
- Documentación técnica.

### Fase 12 — Implementación

**Estado:** Pendiente.

Desarrollo progresivo por funcionalidades completas, priorizando los procesos fundamentales del colegio.

### Fase 13 — Pruebas y calidad

**Estado:** Pendiente.

Validación funcional, pruebas automatizadas, integridad de datos, seguridad y aceptación de usuarios.

### Fase 14 — Despliegue y validación

**Estado:** Pendiente.

Puesta en funcionamiento, capacitación, respaldos, monitoreo y evaluación de los resultados.

## 4. Criterios para avanzar entre fases

No se avanzará automáticamente por haber completado una lista de tareas.

Cada fase deberá contar con:

1. Objetivo definido.
2. Actividades completadas.
3. Entregables documentados.
4. Preguntas relevantes identificadas.
5. Revisión del usuario.
6. Aprobación explícita.

## 5. Control de cambios

Las nuevas necesidades se registrarán y evaluarán antes de incorporarse al alcance.

Las ideas que no sean necesarias para la primera versión se conservarán en `WISHLIST.md`.

Las decisiones aprobadas se registrarán en `DECISION-LOG.md`.

## 6. Fuente oficial

La documentación aprobada y versionada en el repositorio Git será la fuente oficial del proyecto.

Las conversaciones de ChatGPT servirán como espacios de análisis y elaboración de propuestas, pero no sustituirán la documentación oficial.
