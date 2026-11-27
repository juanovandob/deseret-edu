# Deseret Edu

# Reglas de negocio: ciclo de vida del estudiante y gestión académica

**Identificador:** BA-02\
**Versión:** 1.0\
**Estado:** Borrador para revisión\
**Área:** Análisis de negocio\
**Proyecto:** Deseret Edu

---

## 1. Propósito y alcance

Este documento reúne las reglas de negocio acordadas para gestionar el
ciclo de vida académico y administrativo de los estudiantes en Deseret
Edu.

Incluye:

- Inscripciones, reinscripciones, promoción y repitencia.
- Retiros y reingresos.
- Admisiones por traslado.
- Calificaciones ordinarias y recuperaciones.
- Asistencia como criterio configurable para acceder a recuperación.
- Expedientes físicos y documentación oficial digital.
- Correcciones administrativas y académicas.
- Cierre de ciclos escolares.

Este documento no define todavía actores, roles, permisos detallados,
pantallas, arquitectura ni diseño técnico. Esos aspectos se analizarán
en sus etapas correspondientes.

## 2. Principios generales

1.  **Cumplimiento normativo:** la promoción y recuperación se
    determinan conforme al CNB de Guatemala y al Reglamento de
    Evaluación de los Aprendizajes aplicable.
2.  **Flexibilidad institucional:** las configuraciones del sistema
    permiten adaptar procedimientos del colegio sin alterar las reglas
    normativas.
3.  **Integridad histórica:** los registros de ciclos anteriores deben
    conservarse y no sobrescribirse al iniciar un nuevo ciclo.
4.  **Trazabilidad:** las modificaciones relevantes deben dejar
    constancia de qué cambió, cuándo y quién realizó el cambio.
5.  **Continuidad del estudiante:** un retiro, reingreso o cambio de
    grado no crea una identidad nueva ni elimina el historial del
    estudiante.
6.  **Separación de resultados:** las notas ordinarias, las notas de
    recuperación y los resultados definitivos se conservan
    diferenciados.

## 3. Estructura curricular y clasificación de cursos

### 3.1. Estructura curricular por ciclo

La estructura curricular se organiza según el nivel, grado y ciclo
escolar. Puede incluir áreas, subáreas y cursos o asignaturas utilizados
por el colegio.

La configuración curricular de un ciclo no debe modificar los registros
académicos de ciclos anteriores.

### 3.2. Cursos base y cursos adicionales

Para efectos de promoción y recuperación, Deseret Edu debe distinguir
entre:

- **Cursos base:** los que corresponden al plan curricular base del
  CNB para el nivel y grado.
- **Cursos adicionales o institucionales:** cursos impartidos por el
  colegio que no forman parte de la base utilizada para determinar la
  promoción.

La promoción se determina estrictamente con los cursos base del CNB. Los
cursos adicionales:

- Pueden tener calificaciones propias.
- Pueden mostrarse u ocultarse en la boleta mediante configuración.
- No participan en la promoción.
- No cuentan para calcular el límite de cursos recuperables.

La visibilidad de un curso en la boleta no cambia su clasificación ni su
participación en la promoción.

### 3.3. Cursos adicionales identificados

Nivel y grado Curso Clasificación

---

Primaria Computación Adicional
Segundo básico Física Fundamental Adicional
Segundo básico Contabilidad Adicional
Tercero básico Contabilidad Adicional

En tercero básico, el curso que el colegio denomina Física Fundamental
corresponde al curso base de **Ciencias Naturales**. Debe tratarse como
curso base del CNB y participar en la promoción y recuperación bajo esa
clasificación.

En básico, TAC y Computación representan el mismo curso dentro de la
estructura utilizada por el colegio; no deben registrarse como dos
cursos distintos.

### 3.4. Expresión Artística

Actualmente, el colegio registra una única calificación general de
Expresión Artística.

El sistema deberá permitir que, en el futuro, se incorporen subáreas.
Cuando existan subáreas activas, se registrarán sus calificaciones y la
nota general de Expresión Artística se calculará mediante el promedio de
las subáreas activas.

Cuando no existan subáreas configuradas, se registrará directamente una
calificación general.

La incorporación futura de subáreas no debe alterar los registros
históricos de ciclos anteriores.

## 4. Ciclos escolares, grados y secciones

### 4.1. Ciclos escolares

El colegio trabaja con ciclos escolares anuales, actualmente de enero a
octubre. Cada ciclo contiene los grados y secciones correspondientes.

Los registros académicos y administrativos de cada ciclo deben
conservarse de forma independiente.

### 4.2. Grados y secciones

- Cada grado puede tener una o varias secciones.
- Cada sección contiene estudiantes inscritos en el grado
  correspondiente.
- Los docentes se asignan a las secciones según la organización del
  colegio.
- La identificación de las secciones es independiente por grado.
- El sistema debe permitir cambios de sección durante el ciclo
  escolar.

### 4.3. Cambios de sección

Se permitirá trasladar a un estudiante entre secciones del mismo grado
durante el ciclo.

El cambio debe:

- Registrar la fecha efectiva.
- Conservar el historial de secciones anteriores.
- Mantener las calificaciones y asistencias del estudiante.
- Evitar duplicar o perder información académica.

Al promover al estudiante al siguiente grado, se podrá conservar como
referencia la sección de origen, pero deberá ser posible asignarlo a
otra sección.

## 5. Inscripción y continuidad del estudiante

### 5.1. Matrícula ordinaria

La matrícula ordinaria se realiza antes del inicio del ciclo escolar.

Cada inscripción debe relacionar al estudiante con un ciclo escolar,
grado y sección. Una nueva inscripción no debe sobrescribir las
inscripciones de ciclos anteriores.

### 5.2. Promoción y reinscripción

Cuando un estudiante cumple los criterios de promoción, podrá
inscribirse en el grado siguiente para el nuevo ciclo escolar.

La promoción podrá gestionarse:

- Individualmente.
- En bloque para un grupo de estudiantes.

El sistema debe permitir revisar y ajustar la sección asignada para el
siguiente ciclo.

### 5.3. Repitencia

Cuando un estudiante no cumple los criterios de promoción, incluso
después de las recuperaciones correspondientes, podrá inscribirse
nuevamente en el mismo grado en el siguiente ciclo.

Reglas:

1.  El resultado del ciclo finalizado permanece como **No Promovido**.
2.  Se conservan las calificaciones ordinarias y de recuperación del
    ciclo anterior.
3.  Se crea una nueva inscripción para el siguiente ciclo.
4.  El estudiante conserva su identidad y su historial.
5.  Si se inscribe nuevamente en el mismo grado después de haber quedado
    No Promovido en el ciclo anterior, el sistema lo identifica
    automáticamente como **repitente**.

La identificación de repitencia es informativa y administrativa; no
constituye una condición adicional de promoción.

### 5.4. Retiros

El colegio debe registrar formalmente el retiro de un estudiante. El
registro debe contemplar, como mínimo:

- Fecha del retiro.
- Motivo del retiro.
- Ciclo escolar.
- Grado y sección.
- Observaciones, cuando correspondan.

El retiro no elimina ni modifica los registros académicos o
administrativos anteriores.

### 5.5. Reingreso

Un estudiante retirado puede regresar al colegio en un ciclo posterior.

Cuando regrese:

- Se utilizará el registro existente del estudiante.
- Se conservará su historial académico y administrativo.
- Se creará una nueva inscripción para el ciclo correspondiente.
- Se asignarán el grado y la sección correspondientes.
- Se conservará el historial de retiros y reingresos.

No se debe crear un registro duplicado del estudiante por el hecho de
regresar.

## 6. Expedientes y documentación institucional

### 6.1. Expediente físico individual

El colegio conserva un expediente físico por estudiante. Deseret Edu
debe permitir controlar su estado independientemente del estado de
inscripción.

Estados definidos:

---

Estado Descripción

---

En custodia El expediente físico permanece en
el colegio.

Pendiente de entrega Está prevista su entrega, pero
todavía no se ha realizado.

Entregado El expediente físico fue entregado
al estudiante o encargado.

---

Cuando se entregue el expediente, se registrarán la fecha de entrega y
la persona que lo recibió. También podrán registrarse observaciones.

Un estudiante puede estar retirado y mantener su expediente físico **En
custodia** del colegio.

### 6.2. Documentación oficial digital

El colegio conserva escaneados los cuadros oficiales generados por el
sistema SIRE de Guatemala:

- Cuadros finales.
- Cuadros de recuperación.

Estos documentos corresponden al grado completo, no al expediente
individual de cada estudiante.

Deseret Edu deberá contemplar su organización por ciclo escolar y grado.
No deben confundirse con los expedientes físicos individuales.

## 7. Calificaciones y evaluación

### 7.1. Calificaciones ordinarias

Las calificaciones ordinarias corresponden a las evaluaciones realizadas
durante el ciclo escolar.

La nota final ordinaria se obtiene conforme a las reglas de evaluación
aplicables y al promedio de las unidades o bimestres correspondientes.

El sistema debe conservar los resultados de los períodos y la nota final
ordinaria.

### 7.2. Correcciones de calificaciones

Se permitirá corregir calificaciones después de su registro, incluso
cuando el período correspondiente esté cerrado.

Las correcciones deben:

- Estar restringidas a personal autorizado.
- Conservar el valor anterior.
- Registrar el nuevo valor.
- Registrar quién realizó el cambio y cuándo.
- Registrar el motivo de la corrección.

Si una corrección afecta resultados académicos o de promoción, deberán
actualizarse los resultados correspondientes, conservando la
trazabilidad.

## 8. Promoción académica

### 8.1. Regla general

La promoción se determina estrictamente conforme al CNB de Guatemala y
al Reglamento de Evaluación de los Aprendizajes.

Solo participan las áreas, subáreas, asignaturas o equivalentes que
forman parte del plan curricular base del CNB para el nivel y grado
correspondiente. Los cursos adicionales institucionales no participan.

### 8.2. Nota mínima y criterios por nivel

La nota mínima de aprobación es de 60 puntos, aplicando los criterios
específicos de promoción establecidos para cada nivel y grado.

**Primero, segundo y tercero primaria:**

- Mínimo de 60 puntos en Matemáticas.
- Mínimo de 60 puntos en cada subárea de Comunicación y Lenguaje L1,
  L2 y L3, donde aplique.
- Mínimo de 60 puntos al promediar los resultados de las otras áreas.

**Cuarto, quinto y sexto primaria:**

- Mínimo de 60 puntos en cada área, subárea, asignatura o equivalente
  correspondiente.

**Ciclo básico:**

- Mínimo de 60 puntos en cada área, subárea, asignatura o equivalente
  del plan de estudios base.

La evaluación de promoción debe aplicar estos criterios y no una regla
genérica de aprobación individual para todos los cursos de todos los
grados.

## 9. Recuperaciones

### 9.1. Oportunidad y límites

El sistema debe contemplar la oportunidad ordinaria de recuperación
establecida en el Reglamento, respetando sus condiciones y límites.

---

Nivel y grado Límite de recuperación

---

Primero primaria No aplica recuperación ordinaria

Segundo primaria No aplica recuperación ordinaria

Tercero primaria No aplica recuperación ordinaria

Cuarto a sexto primaria Hasta 3 áreas, subáreas o
asignaturas

Ciclo básico Hasta 3 cursos cuando el total del
plan base es de 9 o menos

Ciclo básico Hasta 4 cursos cuando el total del
plan base es mayor de 9

---

Para calcular los límites solo se consideran los cursos base del CNB.
Los cursos adicionales no cuentan.

### 9.2. Requisito de asistencia

El Reglamento establece un requisito mínimo de 80 % de asistencia para
acceder a recuperación.

Deseret Edu deberá:

- Registrar las asistencias y ausencias.
- Calcular automáticamente el porcentaje de asistencia.
- Permitir consultar el historial de asistencia.
- Determinar si el estudiante cumple el porcentaje requerido.

Se establece una configuración institucional que permitirá activar o
desactivar manualmente la aplicación del requisito de asistencia como
condición para acceder a recuperación.

Cuando el criterio esté activado, el sistema verificará el porcentaje
calculado. Cuando esté desactivado, seguirá registrando y calculando la
asistencia, pero no la utilizará como impedimento para acceder a
recuperación.

Desactivar este criterio no elimina los registros de asistencia ni
modifica los demás requisitos normativos.

### 9.3. Registro de notas de recuperación

Las calificaciones ordinarias y las calificaciones de recuperación se
registran por separado.

La nota ordinaria no se sobrescribe con la nota de recuperación. Para
cada curso recuperado se conservarán:

- La nota final ordinaria.
- La nota obtenida en recuperación.
- El resultado de la recuperación: **Promovido** o **No Promovido**.

Una nota de recuperación igual o superior a 60 permite aprobar el curso.
Una nota inferior a 60 mantiene el curso como No Promovido.

### 9.4. Resultado definitivo después de recuperación

Después de registrar las recuperaciones, el sistema vuelve a evaluar los
criterios de promoción correspondientes.

- Si el estudiante cumple todos los criterios del CNB, el resultado
  definitivo del grado será **Promovido**.
- Si continúa incumpliendo alguno de los criterios, el resultado
  definitivo será **No Promovido**.

Aprobar una recuperación individual no garantiza por sí solo la
promoción del grado.

## 10. Certificados y presentación de resultados

El colegio presenta los resultados en dos partes del certificado.

### 10.1. Anverso: resultados ordinarios

El anverso presenta:

- Cursos correspondientes.
- Notas finales ordinarias.
- Anotación **Promovido** o **No Promovido** por curso.
- Resultado general del grado: **Promovido** o **No Promovido**.

### 10.2. Reverso: resultados de recuperación

El reverso presenta:

- Cursos que necesitaron recuperación.
- Notas obtenidas en recuperación.
- Resultado de cada recuperación: **Promovido** o **No Promovido**.
- Resultado final del grado después de considerar las recuperaciones.

### 10.3. Conservación de resultados

Ambas partes deben conservarse como registros diferenciados. Las
recuperaciones no sobrescriben las notas ordinarias del anverso.

El resultado definitivo refleja la aplicación conjunta de los resultados
ordinarios, las recuperaciones y los criterios de promoción del CNB.

## 11. Admisiones por traslado

### 11.1. Ingreso durante el ciclo escolar

Deseret Edu permitirá registrar admisiones por traslado en cualquier
momento del ciclo escolar.

- No habrá una fecha límite programada en el sistema.
- La fecha real de ingreso deberá registrarse.
- La admisión requiere autorización de Dirección.
- La fecha límite, si existe, será una decisión administrativa externa
  al sistema.

### 11.2. Calificaciones de la institución de procedencia

El estudiante que ingrese por traslado presentará la boleta de
calificaciones de los bimestres cursados en la institución anterior.

La administración será responsable de:

1.  Revisar la boleta presentada.
2.  Determinar manualmente a qué cursos del currículo vigente del
    colegio corresponden las calificaciones.
3.  Ingresar las notas en los cursos correspondientes de Deseret Edu.

No se desarrollará un mecanismo automatizado de equivalencias
curriculares. La decisión corresponde a la administración, que ingresará
las notas de acuerdo con el currículo establecido por el colegio.

### 11.3. Procedencia de las calificaciones

Las calificaciones provenientes de otra institución deberán
identificarse como calificaciones de traslado y mantenerse diferenciadas
de las obtenidas en el colegio actual.

Podrán utilizarse para determinar los resultados finales del ciclo
conforme a las reglas de evaluación aplicables.

## 12. Correcciones de inscripciones

Se permitirá corregir errores en las inscripciones, como asignaciones
incorrectas de grado o sección.

Las correcciones deben:

- Estar restringidas a personal autorizado.
- Conservar la trazabilidad de los cambios.
- Evitar la eliminación de inscripciones que ya tengan actividad
  académica sin dejar registro.

Cada inscripción corresponde a un ciclo escolar y conserva su propia
información académica y administrativa. Las inscripciones anteriores no
deben sobrescribirse al crear una nueva.

## 13. Cierre de ciclos escolares

El sistema permitirá cerrar administrativamente un ciclo escolar una vez
completados los procesos académicos correspondientes.

Después del cierre:

- Los registros históricos se conservarán.
- No se permitirán modificaciones ordinarias.
- Las correcciones excepcionales requerirán autorización y dejarán
  trazabilidad.
- La información del ciclo cerrado continuará disponible para
  consulta.

El cierre de un ciclo no debe impedir la consulta de su información
histórica.

## 14. Referencias normativas

La lógica de promoción y recuperación deberá fundamentarse en el
**Reglamento de Evaluación de los Aprendizajes**, Acuerdo Ministerial
1171-2010 del Ministerio de Educación de Guatemala, y en el CNB
aplicable.

Artículos de referencia del Reglamento:

- Artículos 19 y 20: aprobación de unidades y resultados finales.
- Artículo 23: promoción en el nivel primario.
- Artículo 24: promoción en el nivel medio, ciclo básico.
- Artículo 25: recuperación en el nivel primario.
- Artículo 26: recuperación en el nivel medio.
- Artículo 27: calendario y disposiciones de recuperación.
- Artículos 33 y 34: repitencia y condiciones correspondientes.

La aplicación deberá respetar la normativa vigente y sus disposiciones
aplicables. Antes de implementar reglas normativas, deberá verificarse
que no existan reformas o disposiciones posteriores que las modifiquen.

## 15. Temas reservados para etapas posteriores

Los siguientes aspectos no se definen en este documento porque requieren
analizar actores, responsabilidades y procesos específicos:

- Padres de familia, tutores y encargados.
- Datos de contacto y personas autorizadas para recoger estudiantes.
- Requisitos documentales de inscripción y su verificación.
- Actores del sistema, roles y permisos detallados.
- Procesos y responsabilidades específicas de estudiantes, docentes,
  administración y Dirección.

Estos temas se abordarán en el análisis de actores y procesos, evitando
anticipar decisiones sin el contexto correspondiente.

---

**Fin del documento.**
