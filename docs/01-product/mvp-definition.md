# Deseret Edu — Definición del MVP

**Documento:** `03-mvp-definition.md`  
**Fase:** 03 — Definición del MVP  
**Versión:** 2.0  
**Fecha de actualización:** 26 de noviembre de 2026  
**Estado:** Borrador revisado; alcance pendiente de validación y aprobación

---

## 1. Propósito del documento

Este documento establece el alcance inicial del Producto Mínimo Viable (MVP) de Deseret Edu.

La versión anterior fue elaborada para una solución dirigida a varios colegios pequeños. Incluía funcionalidades, releases, estimaciones y criterios de validación asociados a ese enfoque.

La decisión actual es desarrollar Deseret Edu inicialmente para un colegio específico de menos de 100 estudiantes.

Por ello, esta versión revisa el propósito del MVP y establece una base de alcance adaptada a la institución. Las funcionalidades anteriores se consideran antecedentes y candidatas para evaluación, no compromisos que deban implementarse automáticamente.

El objetivo de esta revisión es definir qué necesita el colegio para gestionar sus procesos fundamentales y qué información todavía debemos investigar antes de cerrar el alcance.

## 2. Contexto institucional

El colegio objetivo:

- Tiene menos de 100 estudiantes.
- Ofrece primero a sexto primaria.
- Ofrece primero a tercero básico.
- Contempla incorporar preprimaria en el futuro.
- Tiene actualmente una sección por grado.
- Necesita poder definir varias secciones por grado.
- Utiliza el CNB de Guatemala como referencia curricular, con adaptaciones propias.
- Trabaja con un ciclo escolar anual de enero a octubre.
- Realiza la matrícula ordinaria antes del inicio del ciclo.
- Admite estudiantes por traslado durante el ciclo escolar.

El MVP debe responder a esta realidad y no a necesidades hipotéticas de otros colegios.

## 3. Objetivo del MVP

**Construir una primera versión de Deseret Edu que permita al colegio centralizar y gestionar la información fundamental de sus estudiantes y sus procesos administrativos y académicos durante un ciclo escolar.**

El MVP deberá proporcionar una base confiable para:

- Registrar y consultar estudiantes.
- Gestionar inscripciones y matrículas.
- Organizar ciclos, grados y secciones.
- Administrar los cobros y pagos según las políticas del colegio.
- Registrar asistencia.
- Gestionar calificaciones.
- Generar boletas.
- Conservar el historial de los estudiantes.

El MVP debe resolver procesos completos y relacionados, no limitarse a ofrecer pantallas aisladas.

## 4. Principios para delimitar el MVP

### 4.1. Priorizar las necesidades del colegio

Una funcionalidad se incluirá cuando responda a una necesidad real o a un requisito institucional suficientemente justificado.

### 4.2. Resolver primero los procesos fundamentales

Se dará prioridad a las operaciones necesarias para administrar un ciclo escolar, desde la inscripción hasta el cierre académico.

### 4.3. Mantener la flexibilidad necesaria

El sistema deberá admitir las variaciones que realmente utiliza el colegio, como varias secciones por grado, adaptaciones curriculares y excepciones financieras.

No se construirán mecanismos universales de configuración sin una necesidad demostrada.

### 4.4. Preservar la información histórica

Los registros académicos y administrativos deben conservar el contexto del ciclo en el que fueron generados.

### 4.5. Evitar sobreingeniería

El alcance debe ser viable para el tamaño de la institución y la capacidad de desarrollo disponible.

### 4.6. Separar lo obligatorio de lo futuro

Las ideas interesantes, pero no necesarias para la primera versión, se conservarán en `WISHLIST.md`.

## 5. Áreas funcionales del MVP

Las siguientes áreas constituyen el alcance funcional candidato. Su detalle definitivo dependerá de los resultados de la Fase 04 y de la especificación funcional.

### 5.1. Fundación y configuración institucional

Capacidades candidatas:

- Registrar la información general del colegio.
- Configurar el ciclo escolar.
- Definir niveles y grados.
- Crear y administrar secciones.
- Gestionar usuarios y permisos según sus responsabilidades.
- Mantener un registro de operaciones relevantes.

La configuración debe reflejar la estructura real de la institución.

No se requiere administrar múltiples colegios ni activar módulos por institución.

### 5.2. Estudiantes y expedientes

Capacidades candidatas:

- Registrar estudiantes.
- Consultar y actualizar sus datos.
- Registrar padres, madres o encargados.
- Relacionar responsables con uno o varios estudiantes.
- Consultar el historial académico.
- Registrar documentos y requisitos del expediente según el alcance que se defina.
- Consultar la situación actual del estudiante.

Debe distinguirse la información permanente del estudiante de la información que corresponde a cada ciclo escolar.

### 5.3. Inscripciones y matrículas

Capacidades candidatas:

- Registrar solicitudes de ingreso.
- Gestionar requisitos de inscripción.
- Registrar la admisión.
- Formalizar matrículas.
- Gestionar reinscripciones.
- Registrar ingresos por traslado durante el ciclo.
- Asignar estudiantes a ciclos, grados y secciones.
- Consultar el estado de cada proceso.

La solicitud de ingreso y la matrícula confirmada deben ser conceptos diferenciados.

La promoción académica tampoco debe confundirse con la matrícula del siguiente ciclo.

### 5.4. Estructura curricular y académica

Capacidades candidatas:

- Organizar niveles y grados.
- Definir varias secciones por grado.
- Registrar áreas, subáreas y cursos.
- Organizar el plan de estudios de acuerdo con el CNB y las adaptaciones del colegio.
- Asociar los cursos a los grados correspondientes.
- Registrar la asignación de docentes.
- Mantener el contexto curricular de cada ciclo.

No se debe asumir que la lista de cursos es idéntica para todos los grados ni que las adaptaciones del colegio son permanentes.

### 5.5. Cobros y pagos

Capacidades candidatas:

- Definir conceptos de cobro.
- Registrar tarifas y obligaciones.
- Generar cargos correspondientes a los estudiantes.
- Registrar pagos.
- Consultar saldos y movimientos.
- Registrar descuentos y becas.
- Registrar ajustes o acuerdos particulares autorizados.
- Consultar estados de cuenta.
- Generar reportes administrativos.

Las políticas financieras todavía deben investigarse.

No se ha aprobado todavía un nivel definitivo de flexibilidad para los planes de pago, las becas, los descuentos y las excepciones.

El módulo deberá responder a las políticas reales del colegio sin asumir que todos los conceptos financieros tienen el mismo tratamiento.

### 5.6. Asistencia

Capacidades candidatas:

- Registrar asistencia.
- Consultar registros por estudiante y grupo.
- Registrar ausencias.
- Gestionar justificaciones.
- Corregir registros con trazabilidad.
- Consultar resúmenes de asistencia.

La frecuencia y modalidad exactas del registro todavía deben investigarse.

### 5.7. Calificaciones y evaluación

Capacidades candidatas:

- Configurar períodos de evaluación.
- Organizar cursos y docentes.
- Registrar actividades y evaluaciones.
- Registrar calificaciones.
- Calcular resultados según los criterios definidos por el colegio.
- Revisar registros pendientes.
- Cerrar períodos.
- Conservar calificaciones finales.

No se ha definido todavía el esquema completo de evaluación. Debe investigarse si existen diferencias entre primaria, básico y el futuro nivel de preprimaria.

### 5.8. Boletas y resultados académicos

Capacidades candidatas:

- Consolidar resultados académicos.
- Generar boletas por período.
- Generar resultados finales.
- Consultar boletas anteriores.
- Corregir documentos conforme a un procedimiento autorizado.
- Mantener la relación entre el documento y el ciclo académico correspondiente.

Los formatos y contenidos definitivos de las boletas deberán revisarse con el colegio.

### 5.9. Promoción y continuidad

Capacidades candidatas:

- Identificar estudiantes que pueden avanzar al siguiente grado.
- Promover estudiantes en bloque.
- Promover estudiantes individualmente.
- Excluir casos que requieren revisión.
- Consultar los resultados de la operación.
- Preparar la continuidad para el siguiente ciclo.
- Registrar estudiantes que no continúan.

La promoción y la matrícula del siguiente ciclo serán operaciones distintas.

Sexto primaria y tercero básico son grados terminales de sus respectivos niveles. Los criterios para registrar egreso, continuidad o retiro deberán definirse durante el análisis del negocio.

### 5.10. Retiro e historial académico

Capacidades candidatas:

- Registrar retiros durante el ciclo.
- Registrar la no reinscripción para un nuevo ciclo.
- Registrar traslados.
- Consultar ciclos cursados.
- Consultar grados, cursos y calificaciones finales.
- Preservar el historial académico.

Se ha establecido como requisito del colegio conservar las calificaciones finales durante diez años.

El alcance de la conservación, los datos incluidos, los respaldos y las obligaciones normativas deberán validarse antes de cerrar el diseño.

## 6. Funcionalidades fuera del alcance inicial

Las siguientes capacidades no forman parte del objetivo actual del MVP, salvo que una necesidad institucional justifique reconsiderarlas:

- Administración SaaS.
- Multi-tenancy.
- Administración de múltiples colegios.
- Gestión comercial de clientes y suscripciones.
- Portal de autoservicio para familias.
- Aplicaciones móviles nativas.
- Integraciones externas no requeridas por el colegio.
- Analítica predictiva.
- Automatizaciones avanzadas sin reglas institucionales definidas.
- Constructores genéricos de procesos y formularios.
- Personalización universal para múltiples instituciones.

La exclusión significa que no se priorizarán ahora, no que nunca puedan evaluarse.

## 7. Ideas futuras registradas

Las siguientes ideas deberán mantenerse en `WISHLIST.md`:

### 7.1. Repositorio de documentos oficiales escaneados

El almacenamiento de copias digitales de cuadros oficiales firmados por las autoridades y otros documentos académicos relevantes se implementará en una versión posterior y queda fuera del MVP actual.

Objetivo: facilitar futuras consultas cuando antiguos estudiantes soliciten reposiciones de papelería.

### 7.2. Incorporación de preprimaria

Ampliar la estructura académica para incorporar este nivel, incluyendo sus criterios curriculares, evaluación, asistencia y reportes.

### 7.3. Ampliación del expediente digital

Evaluar la centralización de documentos y antecedentes del estudiante.

Estas ideas no se consideran funcionalidades obligatorias del MVP.

## 8. Conceptos centrales que deben investigarse

El modelo del dominio todavía no está aprobado. Sin embargo, el análisis inicial permite identificar conceptos que probablemente serán importantes:

- Estudiante.
- Responsable o encargado.
- Ciclo escolar.
- Nivel educativo.
- Grado.
- Sección.
- Plan de estudios.
- Curso.
- Matrícula.
- Inscripción.
- Promoción.
- Retiro.
- Cargo.
- Pago.
- Beca.
- Descuento.
- Asistencia.
- Evaluación.
- Calificación.
- Boleta.

La matrícula parece ser un concepto central porque conecta al estudiante con su participación en un ciclo, grado y sección determinados.

Esta hipótesis deberá validarse durante el modelado del dominio. No constituye todavía una decisión de arquitectura o de persistencia.

## 9. Dependencias funcionales preliminares

Las relaciones siguientes son conceptuales y deberán confirmarse durante el análisis del dominio:

1. La información del estudiante es necesaria para inscripciones, matrículas, cobros y registros académicos.
2. La matrícula permite determinar la participación del estudiante en un ciclo, grado y sección.
3. La estructura curricular y las asignaciones académicas son necesarias para registrar calificaciones.
4. Los períodos de evaluación y sus resultados son necesarios para generar boletas.
5. El historial del estudiante necesita conservar la información de los ciclos anteriores.
6. La promoción prepara la continuidad académica, pero no confirma por sí sola la matrícula siguiente.

No se está definiendo todavía una arquitectura técnica ni una estructura de base de datos.

## 10. Priorización inicial

La priorización definitiva se realizará después de documentar los procesos del colegio.

Como orientación inicial:

| Prioridad | Área                             | Justificación                                                                               |
| --------- | -------------------------------- | ------------------------------------------------------------------------------------------- |
| Alta      | Fundación y estructura académica | Necesaria para organizar el funcionamiento institucional.                                   |
| Alta      | Estudiantes y expedientes        | Base de la información del colegio.                                                         |
| Alta      | Inscripciones y matrículas       | Necesarias para administrar la incorporación y continuidad de estudiantes.                  |
| Alta      | Cobros                           | Proceso administrativo que debe comprenderse y organizarse según las políticas del colegio. |
| Alta      | Calificaciones                   | Parte central del seguimiento académico.                                                    |
| Alta      | Boletas                          | Resultado documental de la evaluación.                                                      |
| Alta      | Asistencia                       | Registro recurrente de la actividad escolar.                                                |
| Alta      | Historial y retiros              | Necesarios para preservar la trayectoria del estudiante.                                    |
| Alta      | Promoción                        | Necesaria para cerrar un ciclo y preparar el siguiente.                                     |

La clasificación indica importancia dentro del alcance funcional, no el orden definitivo de construcción.

## 11. Criterios de éxito del MVP

El MVP deberá evaluarse mediante el uso real en el colegio.

Se considerará exitoso cuando:

- La información de los estudiantes esté centralizada y sea consultable.
- La institución pueda gestionar sus matrículas y cambios de ciclo.
- Los responsables puedan registrar y consultar los cobros de acuerdo con las políticas definidas.
- Los docentes puedan registrar asistencia y calificaciones según los procesos acordados.
- La administración pueda generar las boletas correspondientes.
- La promoción grupal e individual pueda ejecutarse de forma controlada.
- Los retiros y las no reinscripciones queden registrados.
- El historial académico pueda consultarse y conservarse.
- Los procesos fundamentales puedan completarse sin depender de transcripciones manuales entre registros independientes.
- Los usuarios del colegio puedan operar el sistema con capacitación razonable.

Los indicadores cuantitativos se definirán después de medir la situación actual y establecer una línea base.

## 12. Riesgos que deben controlarse

| Riesgo                               | Consecuencia posible                                             | Medida de control                                             |
| ------------------------------------ | ---------------------------------------------------------------- | ------------------------------------------------------------- |
| Construir con información incompleta | Retrabajo y funcionalidades que no representan la operación real | Completar el análisis del negocio antes de cerrar requisitos. |
| Flexibilidad excesiva                | Complejidad difícil de mantener                                  | Configurar únicamente necesidades identificadas.              |
| Confundir promoción y matrícula      | Registros incorrectos de continuidad                             | Mantener ambos procesos diferenciados.                        |
| Alterar información histórica        | Pérdida de confianza en calificaciones y documentos              | Preservar el contexto de cada ciclo y registrar correcciones. |
| Errores financieros                  | Saldos incorrectos y reclamos                                    | Validar reglas, cálculos y movimientos.                       |
| Errores académicos                   | Resultados y boletas incorrectos                                 | Validaciones, revisiones y cierres controlados.               |
| Pérdida de documentos                | Dificultad para atender solicitudes futuras                      | Definir una política de respaldo y conservación.              |
| Ampliar demasiado el MVP             | Retrasos y menor calidad                                         | Mantener una priorización basada en necesidades reales.       |

## 13. Preguntas abiertas antes de cerrar el MVP

### Inscripciones y estudiantes

- ¿Qué datos se solicitan?
- ¿Qué documentos son obligatorios?
- ¿Cómo se formaliza una matrícula?
- ¿Cómo se procesa un traslado?
- ¿Qué estados administrativos utiliza el colegio?

### Estructura académica

- ¿Cuál es la distribución curricular por grado?
- ¿Cómo se asignan los docentes?
- ¿Cómo se organizan los períodos?
- ¿Qué características tendrá preprimaria?

### Cobros

- ¿Qué conceptos se cobran?
- ¿Qué tarifas se aplican?
- ¿Cómo se definen las fechas de pago?
- ¿Qué becas y descuentos existen?
- ¿Qué acuerdos particulares se permiten?
- ¿Qué métodos de pago se utilizan?

### Evaluación

- ¿Cómo se calcula la nota de cada curso?
- ¿Cuántos períodos existen?
- ¿Qué criterios determinan la promoción?
- ¿Cómo se resuelven los casos especiales?
- ¿Qué documentos académicos se generan?

### Asistencia

- ¿Quién registra la asistencia?
- ¿Cómo se justifican las ausencias?
- ¿Qué reportes necesita la dirección?

### Historial y documentos

- ¿Qué calificaciones deben conservarse?
- ¿Qué otros documentos se deben preservar?
- ¿Cómo se atienden las solicitudes de antiguos estudiantes?
- ¿Qué requisitos normativos aplican?

## 14. Proceso para cerrar la definición del MVP

Antes de aprobar definitivamente el alcance se deberá:

1. Completar el análisis del negocio.
2. Documentar los procesos y reglas reales.
3. Identificar excepciones y situaciones especiales.
4. Modelar los conceptos principales del dominio.
5. Traducir las necesidades en requisitos funcionales.
6. Priorizar las funcionalidades.
7. Estimar el esfuerzo de implementación.
8. Revisar el alcance con el usuario y la institución.
9. Aprobar formalmente el MVP.

## 15. Declaración de cierre

El MVP de Deseret Edu deberá resolver las necesidades fundamentales del colegio objetivo sin intentar convertirse desde el inicio en una plataforma escolar universal.

Su alcance se definirá a partir de los procesos reales de la institución, dando prioridad a la confiabilidad de la información, la continuidad académica y la reducción del trabajo administrativo.

La primera versión deberá ser suficientemente completa para apoyar la operación escolar, pero suficientemente acotada para poder desarrollarse, probarse y mantenerse con calidad.

**El MVP no se definirá por la cantidad de funcionalidades que podamos construir, sino por los procesos reales del colegio que podamos resolver correctamente.**

---

_Esta versión sustituye el enfoque multi-colegio de la definición anterior. La lista definitiva de funcionalidades, prioridades, releases y estimaciones queda pendiente de revisión después de completar el análisis del negocio._
