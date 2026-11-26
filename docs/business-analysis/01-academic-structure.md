# Deseret Edu — Análisis de estructura académica

**Documento:** 01-academic-structure.md  
**Fase:** 04 — Análisis del negocio  
**Versión:** 0.1  
**Estado:** Borrador para revisión  
**Fecha:** 26 de noviembre de 2026

## 1. Objetivo

Documentar la estructura académica del colegio que utilizará Deseret Edu, identificando niveles educativos, grados, secciones y organización curricular.

Este documento representa el conocimiento recopilado hasta el momento. No constituye todavía un modelo técnico ni una definición de base de datos.

## 2. Niveles educativos

El colegio ofrece actualmente dos niveles:

### Primaria

- Primero primaria.
- Segundo primaria.
- Tercero primaria.
- Cuarto primaria.
- Quinto primaria.
- Sexto primaria.

### Ciclo básico

- Primero básico.
- Segundo básico.
- Tercero básico.

### Preprimaria

La institución contempla incorporar preprimaria en el futuro.

La estructura específica de este nivel todavía debe investigarse.

## 3. Organización de secciones

Actualmente existe una sección por cada grado.

Sin embargo, Deseret Edu debe permitir que un mismo grado tenga varias secciones.

Ejemplo ilustrativo:

| Grado            | Secciones actuales | Posibles secciones futuras |
| ---------------- | -----------------: | -------------------------- |
| Primero primaria |                  1 | A, B, C                    |
| Segundo primaria |                  1 | A, B, C                    |
| Tercero primaria |                  1 | A, B, C                    |
| Cuarto primaria  |                  1 | A, B, C                    |
| Quinto primaria  |                  1 | A, B, C                    |
| Sexto primaria   |                  1 | A, B, C                    |
| Primero básico   |                  1 | A, B, C                    |
| Segundo básico   |                  1 | A, B, C                    |
| Tercero básico   |                  1 | A, B, C                    |

Las secciones concretas y sus denominaciones serán definidas por la administración del colegio.

## 4. Organización curricular

El colegio utiliza el Currículo Nacional Base de Guatemala como referencia para organizar los cursos.

Sin embargo, realiza adaptaciones propias.

Por tanto, se identifican las siguientes necesidades:

- Utilizar el CNB como referencia curricular.
- Permitir que el colegio registre su propia organización de áreas y subáreas.
- Permitir agregar cursos propios.
- Permitir modificar la organización curricular.
- Definir qué cursos corresponden a cada grado.
- Conservar el contexto curricular de cada ciclo escolar.

La lista definitiva de áreas, subáreas y cursos todavía debe recopilarse y validarse con la institución.

## 5. Ciclos escolares

El colegio trabaja con ciclos escolares anuales.

- Inicio: enero.
- Finalización del período lectivo: octubre.

Cada ciclo debe poder conservar su propia organización académica.

Los detalles sobre períodos de evaluación, fechas de cierre, actividades y calendario administrativo todavía están pendientes.

## 6. Promoción académica

Al finalizar el ciclo escolar, la mayoría de los estudiantes que cumplen los criterios del colegio avanza al grado siguiente.

Se identifican dos modalidades necesarias:

- Promoción grupal: permite promover a varios estudiantes de un mismo grado mediante una sola operación.
- Promoción individual: permite resolver casos particulares.

Sexto primaria y tercero básico son grados terminales de sus respectivos niveles.

La promoción académica debe distinguirse de la matrícula del siguiente ciclo.

Un estudiante puede haber sido promovido sin que necesariamente se haya confirmado su matrícula para el siguiente año.

Los criterios específicos de aprobación, reprobación y resolución de excepciones quedan pendientes de documentar.

## 7. Admisiones durante el ciclo

Además de la matrícula ordinaria antes del inicio del ciclo, el colegio admite estudiantes durante el año mediante traslados.

Será necesario investigar:

- Documentación requerida.
- Validación de antecedentes académicos.
- Grado al que se incorpora el estudiante.
- Tratamiento de calificaciones provenientes de otro establecimiento.
- Fecha efectiva de ingreso.
- Disponibilidad de sección.

## 8. Reglas de negocio identificadas

| Código | Regla                                                      |
| ------ | ---------------------------------------------------------- |
| AC-001 | El colegio ofrece primero a sexto primaria.                |
| AC-002 | El colegio ofrece primero a tercero básico.                |
| AC-003 | Un grado puede tener una o varias secciones.               |
| AC-004 | El CNB de Guatemala es la referencia curricular.           |
| AC-005 | El colegio puede adaptar su organización curricular.       |
| AC-006 | El ciclo escolar es anual, de enero a octubre.             |
| AC-007 | La promoción puede realizarse individualmente o en bloque. |
| AC-008 | La promoción y la matrícula son operaciones distintas.     |
| AC-009 | Se admiten estudiantes por traslado durante el ciclo.      |

Los códigos son provisionales y deberán consolidarse en el registro general de reglas del negocio.

## 9. Preguntas pendientes

- ¿Cómo se denominan las secciones actuales?
- ¿Qué áreas, subáreas y cursos tiene cada grado?
- ¿Cuántos períodos de evaluación existen?
- ¿Cómo se distribuyen las fechas del calendario académico?
- ¿Qué criterios determinan la promoción?
- ¿Qué ocurre con los estudiantes que no aprueban?
- ¿Cómo se gestionan los traslados?
- ¿Cómo se incorporan las calificaciones del establecimiento anterior?
- ¿Qué características tendrá el futuro nivel de preprimaria?

## 10. Próxima actividad

Documentar el proceso de admisión e inscripción de estudiantes nuevos, identificando datos personales, responsables, documentos y condiciones de ingreso.

Este análisis servirá posteriormente para modelar los procesos de estudiantes, inscripciones y matrícula.
