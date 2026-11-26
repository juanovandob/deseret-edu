# Deseret Edu — Visión del producto

**Documento:** `deseret-edu-vision.md`  
**Tipo:** Visión estratégica del producto  
**Versión:** 2.0  
**Fecha de actualización:** 26 de noviembre de 2026  
**Estado:** Borrador actualizado para revisión

---

## 1. Propósito del documento

Este documento define la dirección de Deseret Edu: su visión, misión, propuesta de valor, principios estratégicos, diferenciadores y límites de alcance.

La primera versión fue elaborada con una orientación hacia colegios pequeños como segmento de mercado. La decisión actual es desarrollar el sistema inicialmente para una institución educativa específica.

Esta versión adapta la visión a esa realidad y establece criterios para orientar las decisiones de producto durante el análisis, diseño y desarrollo.

Deseret Edu no se plantea actualmente como una plataforma SaaS ni como un sistema para administrar múltiples colegios.

## 2. Contexto del producto

Deseret Edu será un sistema de gestión escolar para un colegio de menos de 100 estudiantes, ubicado en Guatemala.

La institución ofrece actualmente:

- Primero a sexto primaria.
- Primero a tercero básico.

En el futuro contempla incorporar preprimaria.

El colegio utiliza el Currículo Nacional Base de Guatemala como referencia, pero realiza adaptaciones propias en su organización curricular.

Su ciclo escolar es anual, de enero a octubre. La matrícula ordinaria se realiza antes del comienzo del ciclo y se admiten estudiantes por traslado durante el año.

El sistema deberá apoyar los procesos administrativos y académicos de esta institución, respetando sus políticas y procedimientos.

## 3. Visión

**Convertir a Deseret Edu en el sistema de gestión escolar que permita al colegio administrar de manera organizada, confiable y eficiente su información académica y administrativa, acompañando la trayectoria de cada estudiante desde su ingreso hasta su egreso o retiro.**

La visión busca que el colegio disponga de información centralizada y consistente, que sus responsables puedan realizar sus tareas con claridad y que la dirección tenga una visión confiable del funcionamiento institucional.

Deseret Edu deberá facilitar la continuidad de los procesos escolares, preservar el historial de los estudiantes y reducir la dependencia de registros dispersos y procedimientos manuales difíciles de sostener.

El sistema deberá poder acompañar la evolución del colegio, incluida la futura incorporación de preprimaria, sin introducir complejidad innecesaria en su primera etapa.

## 4. Misión

**Comprender y mejorar los procesos administrativos y académicos del colegio mediante una herramienta modular que centralice su información, facilite el trabajo de sus responsables y preserve la integridad de sus registros.**

La misión de Deseret Edu es apoyar a la dirección, administración y docentes en la gestión cotidiana de la institución.

No se trata únicamente de sustituir documentos físicos o hojas de cálculo por pantallas. El propósito es organizar la información y las operaciones relacionadas, facilitar el seguimiento de los procesos y conservar los antecedentes necesarios para tomar decisiones y atender consultas futuras.

## 5. Propuesta de valor

**Deseret Edu busca ofrecer al colegio un lugar centralizado y confiable para gestionar estudiantes, matrículas, cobros, asistencia, calificaciones y boletas, reduciendo el trabajo repetitivo y facilitando el seguimiento de la trayectoria académica de cada estudiante.**

### Para la dirección

- Consultar información institucional de forma organizada.
- Supervisar los procesos académicos y administrativos.
- Identificar pendientes y situaciones que requieren atención.
- Tener mayor confianza en los registros utilizados para tomar decisiones.
- Conservar antecedentes de estudiantes y ciclos anteriores.

### Para secretaría y administración

- Mantener expedientes de estudiantes organizados.
- Gestionar inscripciones, matrículas, retiros y reinscripciones.
- Consultar el estado de los procesos.
- Reducir búsquedas y transcripciones repetitivas.
- Localizar información histórica cuando sea necesaria.

### Para el responsable de cobros

- Registrar conceptos, cargos y pagos.
- Consultar saldos y movimientos.
- Aplicar las políticas financieras definidas por el colegio.
- Mantener el historial de los acuerdos y ajustes autorizados.

### Para los docentes

- Consultar la información académica de sus grupos.
- Registrar asistencia y calificaciones según las responsabilidades asignadas.
- Trabajar con una estructura curricular conocida y organizada.
- Reducir tareas administrativas innecesarias.

### Para padres, encargados y estudiantes

- Recibir información académica y administrativa más consistente.
- Disminuir confusiones causadas por registros desactualizados.
- Facilitar la atención de consultas y solicitudes documentales.

Estos beneficios son resultados esperados. Su cumplimiento deberá comprobarse mediante el uso real del sistema.

## 6. Principios estratégicos

### 6.1. El colegio como referencia principal

Las decisiones de producto deben partir de los procesos reales de la institución objetivo.

No se desarrollarán capacidades genéricas para resolver necesidades hipotéticas de otros colegios si no aportan valor al colegio actual.

### 6.2. Comprender antes de implementar

Los procesos, reglas y excepciones deben investigarse antes de convertirlos en funcionalidades.

No se diseñará una solución basándose únicamente en cómo suponemos que debería trabajar una institución educativa.

### 6.3. Modularidad sin sobreingeniería

El sistema deberá organizarse en módulos con responsabilidades claras.

La modularidad debe facilitar el mantenimiento, la comprensión y la evolución del sistema, no convertirse en un objetivo que justifique complejidad innecesaria.

### 6.4. Integridad y continuidad de la información

Los datos de estudiantes, matrículas, pagos, asistencia y resultados académicos deben conservar su contexto y trazabilidad.

Los cambios posteriores no deben alterar indebidamente los registros históricos.

### 6.5. Adaptación a las políticas del colegio

El sistema debe representar las reglas institucionales de admisión, cobros, becas, evaluación, promoción y documentación.

No debe imponer reglas genéricas que contradigan la operación real del colegio.

### 6.6. Facilidad de uso

Las funciones deben ser comprensibles para las personas que las utilizarán.

El sistema debe considerar que una misma persona puede asumir varias responsabilidades administrativas.

### 6.7. Automatización con control

Las operaciones repetitivas podrán facilitarse mediante acciones grupales o automatizaciones, siempre que se mantenga la posibilidad de revisar excepciones y corregir casos particulares.

### 6.8. Historial y trazabilidad

Los procesos importantes deben permitir conocer qué ocurrió, cuándo ocurrió y quién realizó una operación cuando esa información sea necesaria para el control institucional.

### 6.9. Evolución progresiva

El desarrollo se realizará por etapas. Las funcionalidades futuras no deben comprometer la calidad de las capacidades fundamentales.

### 6.10. Aprendizaje y documentación

Las decisiones importantes deberán justificarse y documentarse. El proyecto debe mantenerse comprensible y permitir que su desarrollo avance de forma ordenada.

## 7. Diferenciadores esperados

En esta etapa, los siguientes elementos representan objetivos de diseño y no ventajas competitivas demostradas frente a otros sistemas.

### 7.1. Ajuste a la operación real del colegio

El sistema se construirá tomando como referencia los procedimientos, calendario y políticas de la institución, en lugar de imponer un flujo genérico.

### 7.2. Continuidad de la trayectoria del estudiante

La información del estudiante deberá mantenerse organizada a través de ciclos escolares, cambios de grado, promociones, traslados y retiros.

### 7.3. Relación entre procesos administrativos y académicos

La matrícula, los cobros, la asistencia y las calificaciones deben utilizar información coherente y relacionada.

### 7.4. Flexibilidad curricular

El CNB de Guatemala será la referencia, pero la organización de áreas, subáreas y cursos deberá admitir las adaptaciones del colegio.

### 7.5. Gestión de operaciones grupales y excepciones

El sistema deberá facilitar operaciones como la promoción de estudiantes en bloque, sin impedir que la administración gestione individualmente los casos especiales.

### 7.6. Preservación de información histórica

La información académica deberá permanecer disponible de acuerdo con las políticas de conservación que se definan y las obligaciones aplicables.

## 8. Qué NO pretende resolver Deseret Edu

### 8.1. No pretende ser una plataforma SaaS en esta etapa

El objetivo actual no es comercializar el sistema ni administrar múltiples instituciones educativas.

No se incorporará multi-tenancy ni infraestructura de gestión de clientes institucionales sin una decisión futura que justifique ese cambio.

### 8.2. No pretende sustituir el criterio de las autoridades del colegio

El sistema facilitará operaciones y controles, pero las decisiones de admisión, promoción, autorización de becas, correcciones y otras excepciones corresponderán a las personas autorizadas.

### 8.3. No pretende definir el currículo oficial

El sistema debe permitir representar la organización curricular utilizada por el colegio. No sustituye al CNB ni determina las disposiciones educativas oficiales.

### 8.4. No pretende imponer una política financiera

El colegio define sus precios, conceptos de cobro, fechas, becas, descuentos y acuerdos particulares. Deseret Edu deberá ayudar a administrar esas reglas.

### 8.5. No pretende automatizar todas las excepciones

Las situaciones particulares deberán poder revisarse y resolverse con intervención humana cuando corresponda.

### 8.6. No pretende abarcar toda la administración institucional desde el inicio

El foco inicial está en los procesos académicos y administrativos identificados como prioritarios. Otras áreas se evaluarán por separado.

### 8.7. No pretende incorporar funcionalidades sin una necesidad identificada

La Wishlist no equivale a un compromiso de desarrollo. Cada propuesta deberá evaluarse según su valor para el colegio.

## 9. Criterios para evaluar futuras funcionalidades

Toda nueva funcionalidad deberá responder a una necesidad concreta de la institución.

Se evaluará con los siguientes criterios:

1. **Necesidad real:** ¿Qué problema del colegio resuelve?
2. **Beneficiario:** ¿Quién necesita la funcionalidad?
3. **Frecuencia:** ¿Con qué frecuencia se presenta la situación?
4. **Impacto:** ¿Qué ocurre si el problema no se resuelve?
5. **Alineación:** ¿Está relacionada con la gestión académica o administrativa que busca cubrir Deseret Edu?
6. **Reducción de trabajo:** ¿Disminuye el esfuerzo total o solamente traslada tareas?
7. **Integridad:** ¿Protege la exactitud y el historial de la información?
8. **Excepciones:** ¿Qué sucede cuando el caso no sigue el procedimiento habitual?
9. **Complejidad:** ¿El beneficio justifica el esfuerzo de construcción y mantenimiento?
10. **Validación:** ¿Podemos comprobar con usuarios del colegio que realmente aporta valor?

Una solicitud no se convertirá automáticamente en una funcionalidad. Primero se documentará, analizará y priorizará.

## 10. Evolución prevista

La evolución del sistema deberá responder a las necesidades del colegio.

Entre los cambios previsibles se encuentran:

- Incorporación futura de preprimaria.
- Ampliación de la organización curricular.
- Evolución de los procesos de inscripción y promoción.
- Mejoras en la administración de cobros y becas.
- Ampliación de la conservación y consulta de documentos históricos.

Estas posibilidades no constituyen compromisos de implementación hasta que sean analizadas y priorizadas.

## 11. Declaración de cierre

Deseret Edu busca convertirse en una herramienta confiable para la gestión académica y administrativa del colegio.

Su valor estará en organizar la información, facilitar los procesos, preservar la trayectoria de los estudiantes y ayudar a que las personas responsables trabajen con mayor claridad y control.

El desarrollo comenzará por comprender la institución y sus reglas reales. La solución crecerá progresivamente, manteniendo una estructura modular y evitando complejidad que no responda a necesidades concretas.

**Deseret Edu debe adaptarse a la operación del colegio, facilitar su evolución y preservar la confianza en su información.**

---

_Documento estratégico adaptado al alcance institucional vigente. Las funcionalidades específicas y las decisiones técnicas se definirán en fases posteriores._
