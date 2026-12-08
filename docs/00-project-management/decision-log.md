# Deseret Edu — Registro de decisiones

**Versión:** 1.0  
**Fecha:** 26 de noviembre de 2026

Este documento registra decisiones que afectan el alcance, las reglas del negocio y la dirección del proyecto.

Una propuesta no se considera aprobada hasta que el usuario la confirme.

## Decisiones aprobadas

### DEC-001 — Desarrollo inicial para una institución específica

**Estado:** Aprobada.

**Decisión:** Desarrollar Deseret Edu inicialmente para un colegio concreto de menos de 100 estudiantes.

**Consecuencias:**

- No implementar multi-tenancy.
- No desarrollar administración SaaS.
- Priorizar los procesos reales del colegio.
- Mantener modularidad y capacidad de evolución.

### DEC-002 — Niveles educativos

**Estado:** Aprobada.

**Decisión:** El colegio ofrece actualmente primaria y ciclo básico, con incorporación futura de preprimaria.

### DEC-003 — Estructura de grados

**Estado:** Aprobada.

**Decisión:**

- Primaria: primero a sexto.
- Básico: primero a tercero.

### DEC-004 — Secciones por grado

**Estado:** Aprobada.

**Decisión:** Actualmente existe una sección por grado, pero el sistema debe permitir definir varias secciones para un mismo grado.

### DEC-005 — Referencia curricular

**Estado:** Aprobada.

**Decisión:** Utilizar el CNB de Guatemala como referencia curricular y permitir adaptaciones del colegio.

### DEC-006 — Ciclo escolar

**Estado:** Aprobada.

**Decisión:** El colegio trabaja con un ciclo escolar anual, de enero a octubre.

### DEC-007 — Modalidades de ingreso

**Estado:** Aprobada.

**Decisión:**

- Matrícula ordinaria antes del inicio del ciclo.
- Admisiones por traslado durante el ciclo escolar.

### DEC-008 — Promoción de estudiantes

**Estado:** Aprobada.

**Decisión:** Permitir promoción grupal y promoción individual al siguiente grado.

La promoción debe distinguirse de la matrícula del siguiente ciclo.

### DEC-009 — Registro de retiro y no continuidad

**Estado:** Aprobada.

**Decisión:** Registrar formalmente los retiros y la no reinscripción de estudiantes.

### DEC-010 — Conservación de calificaciones finales

**Estado:** Aprobada como requisito del colegio; validación normativa pendiente.

**Decisión:** Preservar las calificaciones finales durante 10 años.

### DEC-011 — Repositorio de cuadros oficiales

**Estado:** Aprobada para una versión posterior; fuera del MVP.

**Decisión:** Implementar en una versión posterior un repositorio de copias escaneadas de cuadros oficiales firmados por las autoridades para futuras consultas y reposiciones de papelería.

### DEC-012 — Excepciones al requisito de asistencia para recuperación

**Estado:** Aprobada como regla funcional; sujeta a validación normativa.

**Decisión:** Aplicar el requisito mínimo de 80 % de asistencia como regla general para acceder a recuperación. Dirección podrá autorizar excepciones individuales, registrando quién autorizó, cuándo y el motivo. No se permitirá desactivar el requisito de forma global.

## Decisiones pendientes

### DEC-P01 — Estructura técnica

Definir arquitectura, tecnologías y organización del proyecto después del análisis del negocio.

### DEC-P02 — Estrategia de modelado

Evaluar y aprobar el uso de DDD pragmático y sus límites.

### DEC-P03 — Política de cobros

Definir las reglas reales de tarifas, pagos, becas, descuentos y excepciones.

### DEC-P04 — Reglas de promoción

Documentar los criterios concretos para aprobar, reprobar, promover y resolver casos especiales.

### DEC-P05 — Requisitos de conservación documental

Determinar los documentos que deben conservarse, sus plazos y las obligaciones aplicables.

## Historial de cambios

| Fecha      | Cambio                         |
| ---------- | ------------------------------ |
| 26-11-2026 | Creación inicial del registro. |
