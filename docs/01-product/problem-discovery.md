# Deseret Edu — Diagnóstico del problema y contexto institucional

**Documento:** `deseret-edu-problem-discovery.md`  
**Fase:** 01 — Descubrimiento del problema  
**Versión:** 2.0  
**Fecha de actualización:** 26 de noviembre de 2026  
**Estado:** Borrador actualizado para revisión

---

## 1. Propósito del documento

Este documento establece el contexto institucional de Deseret Edu, identifica los problemas que el sistema busca atender y organiza el conocimiento disponible sobre la operación del colegio.

La primera versión del diagnóstico se elaboró pensando en colegios pequeños como segmento de mercado. Posteriormente se tomó la decisión de desarrollar Deseret Edu inicialmente para una institución concreta.

Por tanto, esta versión conserva los hallazgos y las hipótesis útiles del análisis anterior, pero cambia el alcance: el colegio objetivo es ahora la referencia principal para investigar, priorizar y diseñar el sistema.

Este documento no constituye todavía una especificación funcional ni una propuesta técnica. Su propósito es comprender el problema y el funcionamiento institucional antes de decidir cómo resolverlos.

## 2. Contexto de la institución objetivo

### 2.1. Características conocidas

| Característica              | Situación actual                                                             |
| --------------------------- | ---------------------------------------------------------------------------- |
| Tipo de proyecto            | Sistema de gestión escolar para una institución concreta                     |
| Tamaño                      | Menos de 100 estudiantes                                                     |
| País y contexto educativo   | Guatemala                                                                    |
| Niveles actuales            | Primaria y ciclo básico                                                      |
| Niveles futuros             | Se contempla incorporar preprimaria                                          |
| Referencia curricular       | Currículo Nacional Base de Guatemala (CNB), con adaptaciones institucionales |
| Ciclo escolar               | Anual, de enero a octubre                                                    |
| Matrícula ordinaria         | Antes del inicio de cada ciclo                                               |
| Admisiones durante el ciclo | Se admiten estudiantes por traslado                                          |

### 2.2. Estructura académica conocida

**Primaria**

- Primero primaria.
- Segundo primaria.
- Tercero primaria.
- Cuarto primaria.
- Quinto primaria.
- Sexto primaria.

**Ciclo básico**

- Primero básico.
- Segundo básico.
- Tercero básico.

Actualmente existe una sección por grado. Sin embargo, el sistema deberá permitir que un grado tenga más de una sección cuando la institución lo necesite.

La incorporación de preprimaria es una posibilidad futura y deberá analizarse antes de definir sus grados, organización curricular, evaluación y reportes.

### 2.3. Organización curricular

El colegio utiliza el CNB de Guatemala como referencia, pero realiza adaptaciones propias.

Por tanto, el sistema deberá responder a la organización curricular que realmente utilice la institución, sin asumir que todos los cursos, áreas o subáreas son inmutables.

Todavía está pendiente recopilar la distribución concreta de áreas, subáreas y cursos de cada grado.

## 3. Problema que Deseret Edu busca atender

El problema general que orienta el proyecto es la dificultad de administrar de forma consistente la información académica y administrativa del colegio cuando los procesos dependen de registros dispersos, tareas manuales, coordinación entre personas y controles que pueden no estar centralizados.

La primera investigación identificó cinco áreas principales:

1. Inscripciones y matrícula.
2. Cobros.
3. Calificaciones.
4. Boletas.
5. Asistencia.

También se identificaron problemas transversales que pueden afectar a todas ellas:

- Información dispersa.
- Duplicación de datos.
- Dependencia del conocimiento de determinadas personas.
- Falta de seguimiento de tareas pendientes.
- Correcciones tardías.
- Información desactualizada.
- Dificultad para reconstruir el historial de una operación.

Estos puntos constituyen el marco inicial de investigación. Su frecuencia, gravedad y manifestación concreta en el colegio objetivo todavía deben documentarse mediante entrevistas, revisión de documentos y observación de los procesos actuales.

## 4. Dolores administrativos por área

Los siguientes problemas son hipótesis que deben contrastarse con la realidad del colegio.

### 4.1. Inscripciones y matrícula

Problemas que conviene investigar:

- Expedientes incompletos.
- Datos repetidos o inconsistentes.
- Documentos pendientes.
- Dificultad para conocer el estado de una solicitud.
- Diferencias entre estudiantes admitidos y estudiantes con matrícula confirmada.
- Trabajo manual al reinscribir estudiantes para un nuevo ciclo.
- Dificultad para gestionar ingresos por traslado durante el ciclo.

La dirección necesita conocer la matrícula real y la disponibilidad de grupos. La administración necesita identificar qué solicitudes están pendientes y qué estudiantes han completado el proceso.

### 4.2. Cobros

Problemas que conviene investigar:

- Registro de pagos y comprobantes.
- Seguimiento de saldos pendientes.
- Diferencias entre los importes esperados y los recibidos.
- Manejo de cuotas y conceptos de cobro.
- Becas, descuentos y acuerdos particulares.
- Consultas de padres o encargados.
- Elaboración de reportes de ingresos.

No se asumirá que el colegio utiliza una política financiera estándar. Las tarifas, fechas, conceptos, becas y excepciones deberán documentarse a partir de sus prácticas reales.

### 4.3. Calificaciones

Problemas que conviene investigar:

- Distribución de cursos y docentes.
- Registro de actividades y evaluaciones.
- Consolidación de resultados.
- Seguimiento de calificaciones pendientes.
- Correcciones posteriores.
- Diferencias entre criterios de evaluación según el nivel.
- Cierre de períodos y del ciclo escolar.

El CNB constituye una referencia curricular, pero las adaptaciones del colegio deben conocerse antes de definir el funcionamiento del registro académico.

### 4.4. Boletas y documentación académica

Problemas que conviene investigar:

- Consolidación de calificaciones.
- Revisión de resultados.
- Preparación y entrega de boletas.
- Correcciones de documentos ya emitidos.
- Emisión de documentos de ciclos anteriores.
- Atención de solicitudes de antiguos estudiantes.

La institución ha identificado la importancia de conservar las calificaciones finales durante diez años. El alcance documental y los criterios normativos de conservación deberán validarse.

### 4.5. Asistencia

Problemas que conviene investigar:

- Registro de asistencia.
- Corrección de registros.
- Justificación de ausencias.
- Consulta de ausencias acumuladas.
- Seguimiento de situaciones que requieren atención.
- Responsabilidades de docentes y administración.

Todavía no se ha definido si la asistencia se registra por día, por clase o mediante otra organización.

## 5. Recorrido del estudiante

El recorrido del estudiante debe analizarse como un proceso continuo, desde su ingreso hasta su retiro o finalización de estudios.

Con la información recopilada hasta ahora, se identifican estas etapas:

1. Solicitud de ingreso.
2. Revisión de requisitos y admisión.
3. Formalización de la matrícula.
4. Incorporación a un ciclo, grado y sección.
5. Registro de obligaciones y pagos.
6. Participación en las actividades académicas.
7. Registro de asistencia.
8. Registro y revisión de calificaciones.
9. Cierre de períodos y del ciclo.
10. Promoción o determinación de la situación académica.
11. Matrícula para el siguiente ciclo, retiro o egreso.
12. Conservación y consulta del historial académico.

Este recorrido incluye dos modalidades de ingreso conocidas:

- Matrícula ordinaria antes del comienzo del ciclo.
- Admisión por traslado durante el ciclo.

También debe contemplar la continuidad de estudiantes que ya pertenecen al colegio.

### 5.1. Promoción y continuidad

La mayoría de los estudiantes que cumplen los criterios institucionales avanza al grado siguiente.

El colegio necesita poder realizar la promoción:

- En bloque, para procesar a un grupo de estudiantes de un mismo grado.
- Individualmente, para resolver casos particulares.

La promoción académica no equivale a la matrícula del siguiente ciclo. Un estudiante puede estar promovido y todavía no haber confirmado su continuidad.

Sexto primaria y tercero básico son grados terminales de sus respectivos niveles. La situación posterior de cada estudiante debe registrarse de acuerdo con lo que efectivamente ocurra.

### 5.2. Retiro y no reinscripción

La institución considera necesario registrar formalmente cuando un estudiante se retira o no continúa en el siguiente ciclo.

El historial no debe desaparecer por el hecho de que el estudiante deje de estar activo.

Se ha establecido como requisito del colegio preservar las calificaciones finales durante diez años. Este plazo queda pendiente de validación frente a las disposiciones y obligaciones documentales aplicables.

## 6. Actores institucionales

El diagnóstico anterior identificó los siguientes actores habituales. Su distribución real de responsabilidades en el colegio todavía debe confirmarse.

| Actor                       | Participación que debe investigarse                      |
| --------------------------- | -------------------------------------------------------- |
| Dirección                   | Supervisión, autorizaciones y decisiones institucionales |
| Secretaría o administración | Expedientes, inscripciones, documentos y coordinación    |
| Responsable de cobros       | Registro de cargos, pagos y saldos                       |
| Docentes                    | Asistencia, evaluaciones y calificaciones                |
| Padres o encargados         | Entrega de información, documentos y pagos               |
| Estudiantes                 | Participación en los procesos académicos                 |

Una misma persona puede desempeñar más de una función. No se debe asumir que existe un departamento independiente para cada responsabilidad.

## 7. Dimensiones para evaluar los problemas

Cada problema identificado deberá analizarse considerando:

| Dimensión    | Pregunta                                                          |
| ------------ | ----------------------------------------------------------------- |
| Frecuencia   | ¿Con qué frecuencia ocurre?                                       |
| Tiempo       | ¿Cuánto tiempo requiere resolverlo?                               |
| Retrabajo    | ¿Cuántas veces debe corregirse o repetirse?                       |
| Coordinación | ¿Cuántas personas intervienen?                                    |
| Espera       | ¿Cuánto tiempo depende de una respuesta o autorización?           |
| Consecuencia | ¿Qué ocurre cuando el proceso falla?                              |
| Evidencia    | ¿Existe un ejemplo, documento o registro que permita comprobarlo? |

La prioridad no se determinará solamente por el tiempo invertido. Un error poco frecuente puede ser muy importante si afecta una calificación, un pago o un documento oficial.

## 8. Alcance institucional actual

Deseret Edu se desarrollará inicialmente para este colegio.

No se contempla en esta etapa:

- Comercializar una plataforma SaaS.
- Administrar múltiples colegios.
- Implementar multi-tenancy.
- Construir configuraciones universales para instituciones con políticas distintas.

La solución deberá ser modular y mantenible, pero sus decisiones se justificarán por las necesidades del colegio objetivo.

## 9. Preguntas pendientes de investigación

### Estructura académica

- ¿Cuáles son las secciones y cómo se denominan?
- ¿Qué áreas, subáreas y cursos se imparten en cada grado?
- ¿Qué modificaciones concretas realiza el colegio al CNB?
- ¿Cómo se organiza el calendario de evaluaciones?

### Inscripciones

- ¿Qué datos y documentos se solicitan?
- ¿Cómo se formaliza la matrícula?
- ¿Cómo se gestiona un traslado?
- ¿Cómo se decide la asignación de grado y sección?

### Promoción y retiro

- ¿Cuáles son los criterios para promover o no promover?
- ¿Cómo se resuelven los casos particulares?
- ¿Cómo se registra el retiro?
- ¿Qué sucede con los estudiantes que finalizan sexto primaria o tercero básico?

### Cobros

- ¿Qué conceptos se cobran?
- ¿Cómo se establecen los precios?
- ¿Cómo funcionan las becas y descuentos?
- ¿Qué métodos de pago se aceptan?
- ¿Cómo se registran acuerdos particulares?

### Evaluación y boletas

- ¿Cuántos períodos de evaluación existen?
- ¿Cómo se distribuyen las calificaciones?
- ¿Qué documentos se entregan a las familias?
- ¿Cómo se realizan las correcciones?

### Asistencia

- ¿Quién registra la asistencia?
- ¿Con qué frecuencia?
- ¿Cómo se justifican y corrigen ausencias?

### Conservación documental

- ¿Qué registros se conservan actualmente?
- ¿Qué documentos oficiales se reciben o generan?
- ¿Qué obligaciones de conservación aplican?

## 10. Próxima actividad

Continuar el análisis del proceso de admisión e inscripción, comenzando por los datos personales y documentos que el colegio solicita a los padres o encargados.

---

**Nota de control:** este documento describe el contexto conocido y las preguntas de investigación. No debe interpretarse como prueba de que todos los problemas identificados ocurren actualmente en el colegio. Las hipótesis deberán validarse antes de convertirse en requisitos.
