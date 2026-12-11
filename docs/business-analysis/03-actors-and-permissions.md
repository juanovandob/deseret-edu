# 03. Análisis de actores y permisos

## 1. Objetivo

Este documento define los actores que utilizarán Deseret Edu durante su primera versión, sus responsabilidades, permisos de acceso y restricciones aplicables.

Su propósito es establecer una separación clara entre las funciones académicas, administrativas y técnicas del colegio, garantizando que cada usuario tenga acceso únicamente a las operaciones y a la información necesarias para desempeñar sus responsabilidades.

## 2. Alcance

Durante la primera versión de Deseret Edu se contemplan cuatro actores principales:

1. Dirección.
2. Administración.
3. Docentes.
4. Administrador del sistema.

Los padres de familia y estudiantes participan en los procesos escolares, pero no tendrán cuentas ni acceso directo al sistema durante esta etapa.

## 3. Definición de actores

### 3.1. Dirección

Es la autoridad responsable de supervisar y dirigir los procesos académicos y administrativos del colegio.

Tiene todos los permisos de Administración, además de los permisos y facultades propios de Dirección para autorizar y realizar modificaciones que requieren autoridad institucional.

Responsabilidades principales:

- Gestionar los procesos administrativos y académicos.
- Ejercer en Caja y Cobros todos los permisos de Administración, además de sus facultades propias de supervisión.
- Consultar información de todos los estudiantes.
- Consultar calificaciones y asistencia de todo el colegio.
- Consultar y generar reportes académicos y administrativos.
- Autorizar o rechazar solicitudes de corrección de calificaciones finales.
- Realizar directamente las correcciones de calificaciones finales, tanto las autorizadas a partir de solicitudes docentes como las que decida iniciar directamente.
- Consultar y administrar todas las observaciones académicas.
- Gestionar las asignaciones docentes.
- Autorizar cambios en la estructura académica.
- Autorizar excepciones individuales al requisito de asistencia para acceder a recuperación, dejando constancia del motivo.
- Realizar modificaciones excepcionales en registros históricos de asistencia.
- Supervisar los procesos de inscripción, matrícula, traslado y retiro.

Dirección tendrá autoridad sobre las decisiones académicas e institucionales, pero no será responsable de la administración técnica de las cuentas y permisos.

### 3.2. Administración

Representa al personal encargado de ejecutar los procesos administrativos y académicos cotidianos del colegio.

Responsabilidades principales:

- Crear, modificar y gestionar inscripciones.
- Registrar reinscripciones, traslados y retiros.
- Registrar cargos y pagos, aplicar pagos a cargos y operar Caja conforme a los requisitos del módulo financiero.
- Consultar información de todos los estudiantes.
- Consultar calificaciones de todos los grados, secciones y cursos.
- Consultar y generar reportes generales de calificaciones.
- Consultar y generar reportes de asistencia.
- Registrar y corregir asistencia durante el período permitido.
- Gestionar las asignaciones docentes.
- Consultar y administrar sus propias observaciones académicas.
- Solicitar a Dirección la autorización de cambios en la estructura académica cuando corresponda.

Administración no podrá modificar las calificaciones diarias ni las calificaciones finales de los estudiantes.

Tampoco podrá consultar las observaciones privadas de Dirección ni las observaciones registradas por los docentes.

### 3.3. Docentes

Son responsables de las actividades académicas de los grupos y cursos que tienen asignados.

Responsabilidades principales:

- Registrar las calificaciones diarias de sus cursos.
- Corregir las calificaciones diarias de sus cursos.
- Consultar las calificaciones de sus cursos asignados.
- Solicitar correcciones de calificaciones finales a Dirección.
- Consultar y generar reportes de calificaciones de sus cursos.
- Registrar asistencia según las reglas del nivel educativo.
- Corregir registros de asistencia dentro del período permitido.
- Consultar la asistencia de los grados y secciones que tiene asignados.
- Consultar en modo de solo lectura los medicamentos prescritos de estudiantes en los grados y secciones que tiene asignados.
- Consultar los estudiantes inscritos en sus grupos asignados.
- Consultar el perfil académico de sus estudiantes.
- Registrar y administrar sus propias observaciones académicas.

Los docentes no participarán en los procesos administrativos de inscripción, matrícula, reinscripción, traslado o retiro.

Tampoco tendrán acceso a información administrativa, económica o personal de los estudiantes que no sea necesaria para su labor académica.

### 3.4. Administrador del sistema

Es responsable exclusivamente de la administración técnica y configuración de Deseret Edu.

Sus responsabilidades incluyen:

- Crear, modificar y desactivar cuentas.
- Restablecer contraseñas.
- Asignar y modificar roles.
- Gestionar permisos de acceso.
- Configurar ciclos escolares.
- Gestionar niveles, grados y secciones.
- Configurar la estructura curricular y los cursos.
- Administrar parámetros generales del sistema.
- Ejecutar técnicamente los cambios autorizados en la configuración académica.

No tendrá acceso ordinario a la información académica o administrativa de los estudiantes.

No podrá:

- Consultar expedientes de estudiantes.
- Consultar calificaciones.
- Consultar o modificar asistencia.
- Consultar observaciones académicas.
- Crear o modificar inscripciones.
- Autorizar correcciones académicas.
- Modificar directamente información académica.

La administración técnica no representa autoridad académica ni administrativa dentro del colegio.

Las intervenciones excepcionales de mantenimiento que requieran acceso a información académica deberán contar con autorización de Dirección y quedar debidamente auditadas.

## 4. Gestión de roles y cuentas

### 4.1. Administración de cuentas

La creación y administración de cuentas será responsabilidad exclusiva del Administrador del sistema.

Podrá:

- Crear cuentas.
- Modificar cuentas.
- Activar y desactivar usuarios.
- Restablecer contraseñas.
- Asignar roles.
- Modificar roles.
- Gestionar permisos.

Dirección y Administración podrán solicitar altas, bajas o modificaciones de cuentas, pero no ejecutarlas directamente.

### 4.2. Un rol por cuenta

Cada cuenta tiene exactamente un rol. No existen combinaciones de roles.

Si una persona cumple dos funciones en el colegio (por ejemplo, enseña y además administra), tiene dos cuentas distintas, una por cada función. Cada cuenta tiene su propio usuario y contraseña, y la bitácora distingue en qué función se realizó cada acción.

| Rol | Permisos |
|---|---|
| Dirección | Todos los permisos de Administración, más sus permisos exclusivos |
| Administración | Los propios del rol |
| Docente | Los propios del rol |
| Administrador del sistema | Los propios del rol; no comparte permisos con los demás |

Dirección no es una combinación de roles: es un rol independiente cuyo grupo incluye los permisos de Administración.

## 5. Gestión de calificaciones

### 5.1. Calificaciones diarias

El registro diario de calificaciones es responsabilidad exclusiva del docente asignado al curso.

| Operación | Docente | Administración | Dirección |
|---|---|---|---|
| Registrar calificaciones diarias | Sí, cursos asignados | No | No |
| Consultar calificaciones diarias | Cursos asignados | Todas | Todas |
| Corregir calificaciones diarias | Sí, cursos asignados | No | No |

Dirección y Administración podrán consultar las notas diarias, pero no modificarlas.

### 5.2. Calificaciones finales

Las calificaciones finales tendrán un procedimiento especial de corrección y autorización.

Se contemplan dos mecanismos:

**A. Solicitud de corrección del docente**

1. El docente identifica un error en una calificación final.
2. Presenta una solicitud de corrección.
3. Indica el motivo de la solicitud.
4. Dirección revisa la solicitud.
5. Dirección autoriza o rechaza la corrección.
6. Si la autoriza, Dirección realiza la modificación.

**B. Modificación directa por Dirección**

Dirección podrá modificar directamente una calificación final sin necesidad de una solicitud previa del docente.

Toda modificación directa deberá incluir el motivo correspondiente.

Las modificaciones de calificaciones finales deberán conservar:

- Usuario responsable de la modificación.
- Fecha y hora.
- Estudiante y registro afectado.
- Calificación anterior.
- Calificación nueva.
- Motivo de la modificación.
- Solicitud relacionada, cuando corresponda.

La corrección autorizada será realizada directamente por Dirección; Administración y el Administrador del sistema no podrán ejecutarla.

### 5.3. Consulta de calificaciones

| Actor | Alcance de consulta |
|---|---|
| Docentes | Cursos y grupos asignados |
| Administración | Todos los grados, secciones y cursos |
| Dirección | Todos los grados, secciones y cursos |

Los docentes no podrán consultar las calificaciones de cursos que no tengan asignados.

### 5.4. Reportes de calificaciones

Los docentes podrán generar reportes correspondientes a sus cursos asignados.

Administración y Dirección podrán generar reportes de cualquier curso, grado o sección, incluyendo reportes generales del colegio.

| Actor | Reportes de cursos asignados | Reportes generales |
|---|---|---|
| Docentes | Sí | No |
| Administración | Sí | Sí |
| Dirección | Sí | Sí |

## 6. Gestión de asistencia

### 6.1. Registro de asistencia

El procedimiento de registro será diferente según el nivel educativo.

**Primaria**

- El docente titular del grado y sección será responsable de registrar la asistencia diaria.
- Los demás docentes que impartan cursos en el grupo no tendrán que registrar asistencia.

**Ciclo básico**

- Cualquier docente que tenga asignado al menos un curso en el grado y sección podrá registrar asistencia.
- No es necesario que cada docente registre la asistencia por separado.
- Un único registro diario será suficiente para todo el grupo.

El sistema deberá evitar registros duplicados para un mismo estudiante y fecha.

La autorización de registro de asistencia para Administración y Dirección queda pendiente de definición.

### 6.2. Consulta de asistencia

Dirección y Administración podrán consultar la asistencia de todo el colegio. Cada docente podrá consultar la asistencia únicamente en los grados y secciones que tiene asignados.

| Actor | Alcance |
|---|---|
| Docentes | Grados y secciones asignados |
| Administración | Todo el colegio |
| Dirección | Todo el colegio |

### 6.3. Corrección de asistencia

Durante el mes corriente, cualquier docente podrá corregir los registros de asistencia, independientemente de quién haya realizado el registro original.

Administración y Dirección también podrán realizar correcciones durante ese período.

Una vez finalizado el mes, únicamente Dirección podrá modificar los registros correspondientes a meses anteriores.

| Período | Docentes | Administración | Dirección |
|---|---|---|---|
| Mes corriente | Sí | Sí | Sí |
| Meses anteriores | No | No | Sí |

Todas las modificaciones deberán conservar:

- Usuario que realizó el cambio.
- Fecha y hora.
- Estudiante y registro afectado.
- Valor anterior.
- Valor nuevo.

### 6.4. Reportes de asistencia

La generación de reportes de asistencia será exclusiva de Administración y Dirección.

| Actor | Consultar asistencia | Generar reportes |
|---|---|---|
| Docentes | Sí, en grados y secciones asignados | No |
| Administración | Sí, todo el colegio | Sí |
| Dirección | Sí, todo el colegio | Sí |

## 7. Consulta de estudiantes

### 7.1. Alcance para docentes

Los docentes únicamente podrán consultar estudiantes que tengan una inscripción activa en los grados y secciones donde poseen asignaciones.

No podrán consultar estudiantes retirados ni estudiantes que hayan pertenecido anteriormente a sus grupos, aunque les hayan impartido clases.

Administración y Dirección podrán consultar la información de todos los estudiantes, incluyendo su historial administrativo y académico, según sus permisos.

### 7.2. Perfil académico del estudiante

Los docentes tendrán acceso a un perfil académico básico con la información necesaria para realizar su labor.

Información disponible:

| Información | Acceso docente |
|---|---|
| Nombre completo | Sí |
| Fotografía | Sí |
| Código o número de expediente | Sí |
| Grado y sección | Sí |
| Estado de inscripción | Sí |
| Calificaciones | Sí, según sus asignaciones |
| Asistencia | Sí, en grados y secciones asignados |
| Medicamentos prescritos | Sí, solo lectura para estudiantes de grados y secciones asignados |
| Observaciones académicas | Según permisos de observaciones |

No se mostrará a los docentes:

- Dirección de residencia.
- Teléfonos y datos personales de los encargados.
- Información económica o de pagos.
- Condiciones médicas y enfermedades.
- Documentación administrativa de inscripción.
- Expediente físico y documentos personales.
- Historial de promoción.

La información adicional deberá justificarse por su utilidad académica y contar con permisos específicos si se incorpora posteriormente.

## 8. Gestión de inscripciones y ciclo de vida

La creación y administración de inscripciones será responsabilidad exclusiva de Administración y Dirección.

Los docentes no tendrán acceso a estos procesos.

| Proceso | Docentes | Administración | Dirección |
|---|---|---|---|
| Crear inscripción | No | Sí | Sí |
| Modificar inscripción | No | Sí | Sí |
| Reinscribir estudiante | No | Sí | Sí |
| Registrar traslado | No | Sí | Sí |
| Registrar retiro | No | Sí | Sí |
| Consultar todas las inscripciones | No | Sí | Sí |
| Consultar estudiantes de grupos asignados | Sí | Sí | Sí |

Dirección tendrá todos los permisos de Administración, además de sus facultades especiales.

## 9. Observaciones académicas

Deseret Edu permitirá registrar observaciones académicas relacionadas con el seguimiento de los estudiantes.

Se establecerán reglas diferentes según el actor que registre la observación.

### 9.1. Observaciones registradas por docentes

- Son propias del docente que las registra.
- No requieren clasificación pública o privada.
- El docente autor podrá consultarlas, modificarlas y eliminarlas.
- Dirección podrá consultar, modificar y eliminar todas las observaciones de docentes.

Administración no tendrá acceso a las observaciones registradas por docentes.

### 9.2. Observaciones registradas por Administración y Dirección

Estas observaciones podrán clasificarse mediante dos etiquetas:

**Pública**

- Será visible para los docentes que tengan acceso al estudiante.
- Podrá ser consultada por Dirección.
- Administración podrá consultar sus propias observaciones públicas.
- Administración no podrá consultar observaciones públicas registradas por Dirección.

**Privada**

- Las observaciones privadas registradas por Administración serán visibles únicamente para Administración, como autor, y Dirección.
- Las observaciones privadas registradas por Dirección serán exclusivas de Dirección.
- No serán visibles para docentes.

### 9.3. Matriz de acceso a observaciones

| Tipo de observación | Docentes | Administración | Dirección |
|---|---|---|---|
| Propia del docente | Sí, autor | No | Sí |
| Pública de Administración | Sí | Sí, autor | Sí |
| Privada de Administración | No | Sí, autor | Sí |
| Pública de Dirección | Sí | No | Sí |
| Privada de Dirección | No | No | Sí |

### 9.4. Modificación y eliminación

- Cada docente podrá modificar y eliminar sus propias observaciones.
- Administración podrá modificar y eliminar sus propias observaciones.
- Dirección podrá modificar y eliminar todas las observaciones, independientemente de quién las haya registrado.

Las modificaciones y eliminaciones deberán conservar la trazabilidad.

La información anterior no deberá desaparecer de los registros históricos de auditoría.

Se conservará:

- Autor original.
- Usuario que realizó la modificación o eliminación.
- Fecha y hora.
- Contenido anterior.
- Contenido nuevo, cuando corresponda.
- Motivo, cuando corresponda.

Las observaciones académicas deberán utilizarse para el seguimiento educativo y no para almacenar información personal ajena a esa finalidad.

## 10. Asignaciones docentes

La gestión de asignaciones docentes será responsabilidad de Dirección y Administración.

Los docentes y el Administrador del sistema no podrán modificar asignaciones.

### 10.1. Asignación principal por grado y sección

En primaria, la asignación se realizará tomando como referencia al docente titular.

- Se asignará un docente titular a cada grado y sección.
- El docente titular quedará asignado automáticamente a todos los cursos del grupo.
- La asignación podrá modificarse individualmente para uno o varios cursos.

### 10.2. Excepciones por curso

Cuando un curso sea impartido por un docente diferente al titular:

- Se podrá sustituir la asignación de ese curso.
- El docente especializado quedará como responsable del curso correspondiente.
- Los demás cursos conservarán la asignación del docente titular.

### 10.3. Un único docente por curso

Cada curso de una sección tendrá un único docente responsable durante el ciclo escolar.

No se contempla que dos docentes compartan simultáneamente la responsabilidad de un mismo curso y sección.

### 10.4. Flexibilidad de asignaciones

- Un docente podrá impartir clases en diferentes grados.
- Podrá impartir cursos en primaria y básico.
- Podrá tener asignaciones en diferentes secciones.
- Las asignaciones corresponderán a un ciclo escolar.
- Las asignaciones podrán realizarse después del inicio del ciclo escolar.
- Un grado o sección podrá existir temporalmente sin docente asignado.

El sistema deberá permitir identificar cursos y grupos que todavía no tengan docente asignado.

### 10.5. Historial de asignaciones

Las modificaciones de asignaciones deberán conservar:

- Ciclo escolar.
- Grado y sección.
- Curso.
- Docente anterior.
- Docente nuevo.
- Usuario que realizó el cambio.
- Fecha y hora.

## 11. Configuración académica y técnica

### 11.1. Autoridad sobre la estructura académica

Dirección tendrá la autoridad para decidir y autorizar cambios en la estructura académica del colegio.

Esto incluye:

- Niveles.
- Grados.
- Secciones.
- Cursos.
- Estructura curricular.
- Distribución académica.
- Configuración de ciclos escolares.

Administración podrá comunicar necesidades y solicitar cambios a Dirección.

### 11.2. Ejecución técnica

El Administrador del sistema será responsable de ejecutar técnicamente los cambios autorizados por Dirección.

No podrá decidir unilateralmente modificaciones a la estructura académica.

Cada cambio deberá registrar:

- Quién autorizó.
- Quién ejecutó.
- Fecha y hora.
- Elementos modificados.
- Valores anteriores y nuevos, cuando corresponda.

La configuración histórica de ciclos anteriores deberá conservarse para evitar que los cambios actuales alteren registros académicos históricos.

### 11.3. Excepción: asignaciones docentes

Aunque la asignación de docentes forma parte de la organización académica, su gestión será realizada directamente por Dirección y Administración.

El Administrador del sistema no tendrá permisos para realizar estas asignaciones.

## 12. Comunicación interna

La comunicación interna no formará parte del MVP.

Se contempla para una versión posterior (V2), en la que podría incorporarse un módulo de comunicados.

Los posibles responsables de publicación serán Dirección y Administración, con los docentes como destinatarios iniciales.

Los detalles funcionales, permisos, notificaciones y seguimiento de lectura se definirán durante la planificación de V2.

## 13. Auditoría y trazabilidad

Las operaciones que modifiquen información académica, administrativa o de configuración deberán conservar trazabilidad.

Como mínimo, cuando corresponda, se registrará:

- Usuario responsable.
- Fecha y hora.
- Tipo de operación.
- Registro afectado.
- Valor anterior.
- Valor nuevo.
- Motivo de la modificación.

La auditoría será especialmente importante para:

- Calificaciones.
- Asistencia.
- Observaciones académicas.
- Inscripciones.
- Asignaciones docentes.
- Configuración académica.
- Gestión de cuentas y permisos.

La auditoría no deberá depender únicamente de los datos visibles en las pantallas del sistema. Los registros históricos deberán conservarse aunque la información original sea modificada o eliminada.

## 14. Funcionalidades fuera del alcance del MVP

Las siguientes capacidades quedan fuera de la primera versión:

- Acceso directo de padres de familia.
- Acceso directo de estudiantes.
- Módulo de comunicación interna.
- Publicación de comunicados y notificaciones internas.

Podrán evaluarse e incorporarse en versiones posteriores.

## 15. Decisiones pendientes de definición funcional

La siguiente cuestión deberá resolverse al diseñar el proceso correspondiente:

1. Si Administración y Dirección podrán registrar asistencia directamente.

Los demás permisos y responsabilidades descritos en este documento quedan definidos para el alcance actual.

---

**Estado del documento:** Aprobado para incorporación al repositorio.

**Ruta:** `docs/business-analysis/03-actors-and-permissions.md`
