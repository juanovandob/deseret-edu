# Deseret Edu — Registro de estudiantes e inscripciones

**Ubicación propuesta:** `docs/business-analysis/05-student-records-and-enrollment.md`  
**Estado:** Borrador para revisión  
**Ámbito:** Registro de estudiantes, encargados, expedientes e inscripciones.

## 1. Objetivo

Definir los datos y procesos necesarios para registrar estudiantes, administrar sus encargados y gestionar las inscripciones de cada ciclo escolar.

El diseño debe permitir:

- Registrar estudiantes nuevos y conservar su historial entre ciclos.
- Reutilizar los datos de encargados que tienen más de un estudiante inscrito.
- Controlar los documentos que integran el expediente.
- Gestionar nuevo ingreso, reinscripción, traslado y retiro.
- Importar los datos de estudiantes actuales mediante CSV.

## 2. Registro de estudiantes

Cada estudiante tendrá un expediente digital con un identificador interno único generado por el sistema.

### 2.1 Datos del estudiante

| Campo | Obligatorio | Observaciones |
|---|---|---|
| Nombres | Sí | |
| Apellidos | Sí | |
| Fecha de nacimiento | Sí | |
| Sexo | Sí | |
| Código personal | Según grado | No obligatorio para 1.º primaria; obligatorio para los demás grados. |
| Dirección | Sí | |
| Condiciones médicas o enfermedades | No | Campo independiente. |
| Medicamentos prescritos | No | Campo independiente. |
| Número de expediente | Automático | Único y generado por el sistema. |

La obligatoriedad del código personal se validará durante la inscripción, porque el estudiante puede registrarse antes de que se determine el grado al que ingresará.

### 2.2 Información médica

Las condiciones médicas y los medicamentos prescritos se almacenarán en campos separados y opcionales.

Dirección y Administración podrán consultar ambos campos. Los docentes podrán consultar en modo de solo lectura únicamente los medicamentos prescritos de estudiantes en los grados y secciones que tienen asignados; no tendrán acceso a las condiciones médicas o enfermedades.

## 3. Encargados

El sistema contará con un catálogo reutilizable de encargados.

Una misma persona podrá estar relacionada con varios estudiantes. No será necesario registrar nuevamente a un padre, madre o encargado cada vez que se inscriba a uno de sus hijos.

### 3.1 Datos del encargado

| Campo | Obligatorio | Observaciones |
|---|---|---|
| Nombres | Sí | |
| Apellidos | Sí | |
| Cédula | Sí | Se utilizará para localizar registros existentes. |
| Teléfono principal | Sí | |
| Teléfono adicional 1 | No | |
| Teléfono adicional 2 | No | |
| Correo electrónico | No | |
| Lugar de trabajo | No | |

La cédula se utilizará para buscar posibles registros duplicados. La regla de unicidad deberá validarse antes de implementarla para contemplar posibles casos excepcionales.

### 3.2 Relación entre estudiante y encargado

La relación se almacenará independientemente de la ficha del encargado.

Cada relación deberá permitir registrar:

- Estudiante.
- Encargado.
- Parentesco.
- Si corresponde, identificación del responsable de pago.

Un estudiante podrá tener varios encargados y un encargado podrá estar relacionado con varios estudiantes.

Cada estudiante deberá tener al menos un encargado registrado.

El parentesco pertenece a la relación, no al registro general del encargado, porque una misma persona puede tener distintos vínculos con diferentes estudiantes.

## 4. Expediente y documentos

El sistema permitirá llevar un control de los documentos que integran el expediente del estudiante.

No se plantea inicialmente un repositorio de archivos escaneados. El objetivo de esta funcionalidad es registrar qué documentos fueron recibidos y cuáles están pendientes.

### 4.1 Control de documentos

Durante una inscripción que requiera documentación, Administración podrá:

- Consultar la lista de documentos requeridos para el grado.
- Marcar individualmente los documentos recibidos.
- Consultar los documentos pendientes.
- Utilizar una opción para marcar todos los documentos como recibidos.

Cada registro de recepción deberá conservar quién realizó la acción y cuándo.

El catálogo de documentos requeridos será configurable por ciclo y grado, para permitir cambios administrativos sin modificar el código del sistema.

### 4.2 Requisitos documentales por grado

La siguiente tabla representa lo entendido a partir de los requisitos proporcionados. Los elementos identificados como pendientes de validación no deben convertirse todavía en restricciones definitivas.

| Grado | Documentos requeridos |
|---|---|
| 1.º primaria | Certificado de nacimiento y copia de cédula del encargado. |
| 2.º primaria | Lo anterior, constancia de código personal y certificado aprobado de 1.º primaria. |
| 3.º primaria | Lo anterior y certificado aprobado de 2.º primaria. |
| 4.º primaria | Lo anterior y certificado aprobado de 3.º primaria. |
| 5.º primaria | Lo anterior y certificado aprobado de 4.º primaria. |
| 6.º primaria | Lo anterior y certificado aprobado de 5.º primaria. |
| 1.º básico | Expediente completo de primaria: certificados aprobados de 1.º a 6.º, certificado de nacimiento, constancia de código personal, carta de buena conducta de 6.º primaria y diploma de 6.º primaria. |
| 2.º básico | Lo anterior y certificado aprobado de 1.º básico. |
| 3.º básico | Lo anterior y certificado aprobado de 2.º básico. |

**Pendiente de validación institucional:**

1. Confirmar que la copia de cédula del encargado también es obligatoria para los estudiantes de básico.
2. Confirmar que los requisitos de 2.º y 3.º básico siguen el patrón acumulativo indicado.
3. Confirmar que la carta de buena conducta y el diploma de 6.º primaria siguen siendo requisitos del expediente para 2.º y 3.º básico.

La constancia de código personal será opcional únicamente para 1.º primaria. Los documentos opcionales no bloquearán la matrícula.

## 5. Anotaciones especiales del expediente

Para atender excepciones administrativas, cada estudiante podrá tener anotaciones especiales relacionadas con documentos pendientes u otras situaciones de su expediente.

Ejemplo: un estudiante que actualmente cursa 4.º primaria puede tener pendiente la entrega de un certificado de 1.º primaria.

Cada anotación deberá permitir:

- Registrar el contenido de la observación.
- Identificar quién la creó y cuándo.
- Mantenerla como pendiente o marcarla como resuelta.
- Identificar quién la resolvió y cuándo.

Mientras exista una anotación pendiente, el perfil del estudiante mostrará un aviso visible para Dirección y Administración.

Los docentes no tendrán acceso a estas anotaciones administrativas.

## 6. Tipos de inscripción

El sistema deberá distinguir los siguientes procesos:

- Nuevo ingreso.
- Reinscripción.
- Traslado.
- Reingreso, si corresponde según las reglas de ciclo de vida ya aprobadas.

La inscripción estará vinculada al estudiante, ciclo escolar, grado y sección correspondiente.

Se conservará el historial de inscripciones. Una inscripción de un ciclo anterior no deberá sobrescribirse al registrar al estudiante en un ciclo nuevo.

### 6.1 Nuevo ingreso

Para un estudiante que ingresa por primera vez:

1. Se registra o localiza al estudiante.
2. Se registra o localiza a sus encargados.
3. Se selecciona el ciclo, grado y sección.
4. Se carga la lista de documentos requerida para el grado.
5. Administración registra los documentos recibidos.
6. La inscripción permanece pendiente mientras falten documentos obligatorios.
7. Cuando los documentos obligatorios estén completos, podrá confirmarse la matrícula.

El pago no será una condición para activar la matrícula. La condición establecida es completar la documentación obligatoria.

### 6.2 Reinscripción

Para un estudiante que continúa en el establecimiento:

- Se conserva su expediente existente.
- No se solicita nuevamente la documentación.
- La reinscripción hereda el estado administrativo del expediente.
- Se registra una nueva inscripción para el ciclo correspondiente.
- Se utiliza el mecanismo de anotaciones especiales para dejar constancia de documentos pendientes excepcionales.

La reinscripción podrá pasar directamente a matriculada, conforme a esta regla de expediente existente.

### 6.3 Traslado

El estudiante que ingresa durante el ciclo mediante traslado utilizará los requisitos documentales del grado al que ingresa.

La autorización del traslado corresponde a Dirección, de acuerdo con las reglas de ciclo de vida ya aprobadas.

Se conservará la fecha de ingreso y la información de autorización correspondiente.

### 6.4 Retiro

El retiro deberá conservarse como parte del historial del estudiante y de su inscripción.

Se registrará la fecha y el motivo del retiro, sin eliminar los datos ni los registros anteriores.

## 7. Importación de estudiantes y encargados

La importación CSV es necesaria para cargar los estudiantes que ya pertenecen al establecimiento y facilitar su reinscripción en el ciclo 2027.

La plantilla de importación deberá contemplar los campos definidos en este documento para estudiantes y encargados.

También deberá permitir relacionar un encargado con varios estudiantes sin crear registros duplicados.

### 7.1 Validaciones de importación

Antes de incorporar los registros, el sistema deberá validar:

- Campos obligatorios.
- Formato de fechas.
- Posibles estudiantes duplicados.
- Posibles encargados duplicados mediante cédula.
- Relaciones entre estudiantes y encargados.
- Código personal según el grado de inscripción.

La importación deberá generar un reporte de errores que permita corregir los datos antes de completar la carga.

Se recomienda validar primero una muestra pequeña de registros y posteriormente realizar la importación completa.

## 8. Acceso a la información

| Información | Dirección | Administración | Docentes |
|---|---|---|---|
| Datos generales del estudiante | Sí | Sí | Según permisos docentes ya definidos |
| Datos de encargados | Sí | Sí | No |
| Documentos del expediente | Sí | Sí | No |
| Anotaciones especiales administrativas | Sí | Sí | No |
| Condiciones médicas o enfermedades | Sí | Sí | No |
| Medicamentos prescritos | Sí | Sí | Sí, solo lectura para estudiantes de grados y secciones asignados |

El Administrador del sistema no tendrá acceso ordinario a los expedientes ni a los datos operativos de estudiantes.

## 9. Alcance inicial

Para la primera entrega se consideran prioritarios:

- Registro y edición de estudiantes.
- Catálogo de encargados.
- Relaciones entre estudiantes y encargados.
- Estructura de ciclos, grados y secciones.
- Inscripción de nuevos estudiantes.
- Reinscripción.
- Registro de traslados y retiros.
- Control de documentos requeridos.
- Anotaciones especiales del expediente.
- Importación CSV de estudiantes y encargados.

La digitalización y almacenamiento general de documentos queda fuera de este alcance inicial.

## 10. Pendientes antes de implementar

- [ ] Validar los requisitos documentales de básico.
- [ ] Confirmar la regla de unicidad de la cédula de encargados y sus excepciones.
- [ ] Definir el formato del número de expediente interno.
- [ ] Definir si las anotaciones especiales tendrán categorías o serán texto libre inicialmente.
- [ ] Revisar la plantilla CSV con una muestra real de datos del colegio.

---

**Nota de diseño:** Este documento complementa las reglas de ciclo de vida y actores ya aprobadas. No reemplaza las políticas generales de promoción, estructura académica ni permisos institucionales.
