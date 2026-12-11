# Deseret Edu — Reglas de negocio: inscripciones y cobros

**Identificador:** BA-05  
**Fase:** 04 — Análisis del negocio  
**Versión:** 1.0  
**Estado:** Borrador para revisión  
**Fecha:** 9 de diciembre de 2026  
**Ruta sugerida:** `docs/business-analysis/05-enrollment-and-billing-rules.md`  
**Documentos relacionados:** BA-02 (ciclo de vida del estudiante), 03 (actores y permisos), 04 (caja)

---

## 1. Propósito y alcance

Este documento reúne las reglas de negocio de **inscripciones, datos de estudiantes y encargados, tarifas, cargos, becas, pagos y recibos**, acordadas para la primera salida en producción (primera semana de enero de 2027).

Resuelve la decisión pendiente **DEC-P03 (política de cobros)** en lo que respecta a la primera versión.

Complementa, sin reemplazar:

- **BA-02:** ciclo de vida del estudiante (matrícula, reinscripción, retiro, traslado).
- **03:** roles y permisos.
- **04:** funcionamiento de la caja (apertura, cierre, efectivo esperado).

Fuera de este documento: asistencia, calificaciones, boletas, promoción, desembolsos de la municipalidad y facturación FEL.

Las reglas marcadas como **[Supuesto]** son propuestas que no fueron confirmadas explícitamente y se listan en la sección 10.

---

## 2. Datos de estudiantes y encargados

### 2.1. Estudiante

| Campo | Obligatorio | Notas |
|---|---|---|
| Nombres | Sí | |
| Apellidos | Sí | |
| Fecha de nacimiento | Sí | |
| Sexo | Sí | |
| Dirección | Sí | |
| Código personal | Según grado | Obligatorio en todos los grados excepto primero primaria. |
| Condiciones médicas o enfermedades | No | Campo de texto independiente. |
| Medicamentos que toma | No | Campo de texto independiente. |
| Número de expediente | Automático | Generado por el sistema, único, no editable. |

### 2.2. Encargado

| Campo | Obligatorio | Notas |
|---|---|---|
| Nombres | Sí | |
| Apellidos | Sí | |
| Cédula | Sí | Única en el sistema. |
| Teléfono principal | Sí | |
| Teléfonos adicionales | No | Hasta dos. |
| Correo electrónico | No | |
| Lugar de trabajo | No | |

El **parentesco** no es un dato del encargado: se registra en el vínculo con cada estudiante, porque una misma persona puede ser el padre de un estudiante y el tutor de otro.

### 2.3. Reglas

| Código | Regla |
|---|---|
| STU-01 | El código personal es obligatorio al inscribir en cualquier grado distinto de primero primaria. En primero primaria es opcional, porque el colegio lo genera. |
| STU-02 | El código personal, cuando existe, es único. |
| STU-03 | Existe un catálogo único de encargados. Una persona se registra una sola vez y se vincula a todos sus hijos. |
| STU-04 | Antes de crear un encargado, el sistema busca por cédula. Si existe, lo reutiliza. |
| STU-05 | Un estudiante necesita al menos un encargado para poder inscribirse, y puede tener varios. Uno se designa como **responsable de pago**. |
| STU-06 | Un estudiante que regresa al colegio conserva su registro. No se crea un duplicado (BA-02 §5.5). El sistema advierte si se intenta crear un estudiante con el mismo nombre y fecha de nacimiento que otro existente. |
| STU-07 | Los campos médicos y de medicamentos los ven Administración y Dirección. Los docentes no los ven en esta etapa (03 §7.2). |
| STU-08 | Cada estudiante puede tener **anotaciones especiales** (texto libre). Mientras una anotación esté marcada como pendiente, el perfil del estudiante muestra un aviso visible a Administración y Dirección. Al resolverla se registra quién y cuándo. Estas anotaciones son administrativas y distintas de las observaciones académicas de 03 §9. |

---

## 3. Inscripciones

### 3.1. Tipos de inscripción

| Tipo | Descripción |
|---|---|
| Nuevo ingreso | Estudiante que nunca ha estado en el colegio. |
| Reinscripción | Estudiante que ya está en el colegio y continúa en el siguiente ciclo. |
| Reingreso | Estudiante que se había retirado y regresa en un ciclo posterior. |
| Traslado | Estudiante que ingresa durante el ciclo desde otra institución. Requiere autorización de Dirección (BA-02 §11.1). |

### 3.2. Estados

| Estado | Significado |
|---|---|
| Pendiente | La inscripción está registrada, pero faltan documentos requeridos (o la autorización, en traslados). |
| Matriculada | La matrícula está plenamente activa. |
| Retirada | El estudiante se retiró durante el ciclo. |
| Anulada | La inscripción se registró por error. No se elimina. |

### 3.3. Reglas

| Código | Regla |
|---|---|
| ENR-01 | Cada inscripción relaciona un estudiante con un ciclo, un grado y, cuando corresponde, una sección. |
| ENR-02 | Un estudiante tiene como máximo una inscripción vigente (no anulada) por ciclo. |
| ENR-03 | Si el grado tiene una sola sección, se asigna automáticamente. Si tiene varias, se asigna manualmente y puede quedar pendiente. |
| ENR-04 | Una inscripción pasa a **Matriculada** cuando todos los documentos requeridos están marcados como recibidos. En traslados se requiere además la autorización de Dirección. |
| ENR-05 | Los pagos **no influyen** en el estado de la matrícula. Una matrícula con documentos completos está activa aunque no tenga pagos. |
| ENR-06 | La **reinscripción** no solicita documentos. Se asume que el expediente completo ya está en el colegio. La inscripción nace en estado Matriculada. |
| ENR-07 | Al crear la inscripción se genera el listado de documentos aplicable al grado. Ese listado se conserva como copia propia de la inscripción: cambios posteriores en la configuración no la alteran. |
| ENR-08 | Cada documento se marca como recibido o pendiente. Hay un botón **"Marcar todos"** que marca todos los documentos. Cada marca registra usuario y fecha. |
| ENR-09 | Si se desmarca un documento requerido, la inscripción vuelve a Pendiente. |
| ENR-10 | Los cargos de cobro se generan **al crear la inscripción**, no al confirmarla, para poder recibir pagos mientras faltan documentos. |
| ENR-11 | El **retiro** registra fecha, motivo y observaciones, y no elimina ni modifica registros anteriores (BA-02 §5.4). |
| ENR-12 | La **anulación** de una inscripción la realiza solo Dirección, con motivo, y únicamente si no tiene pagos aplicados. Anula también sus cargos. |
| ENR-13 | En un traslado se registra la fecha real de ingreso. La Administración lo registra y Dirección lo autoriza (con usuario y fecha). El ingreso de notas de la institución anterior corresponde al módulo de calificaciones, posterior a enero. |
| ENR-14 | Se puede corregir el grado o la sección de una inscripción con historial de cambios. **[Supuesto]** Dentro de un mismo nivel, los cargos no cambian. Para pasar de primaria a básico, o al revés, se anula la inscripción y se crea otra. |

### 3.4. Documentos requeridos por grado

Aplican a nuevo ingreso, reingreso y traslado. Los documentos son acumulativos: cada grado exige los certificados de todos los grados anteriores.

| Grado | Obligatorios | Opcionales |
|---|---|---|
| 1º primaria | Certificado de nacimiento; copia de cédula del encargado | Constancia de código personal |
| 2º primaria | Certificado de nacimiento; constancia de código personal; copia de cédula del encargado; certificado de 1º primaria (aprobado) | — |
| 3º primaria | Lo de 2º primaria + certificado de 2º primaria | — |
| 4º primaria | Lo de 3º primaria + certificado de 3º primaria | — |
| 5º primaria | Lo de 4º primaria + certificado de 4º primaria | — |
| 6º primaria | Lo de 5º primaria + certificado de 5º primaria | — |
| 1º básico | Certificado de nacimiento; constancia de código personal; copia de cédula del encargado; certificados de 1º a 6º primaria (aprobados); carta de buena conducta de 6º primaria; diploma de 6º primaria | — |
| 2º básico | Lo de 1º básico + certificado de 1º básico (aprobado) | — |
| 3º básico | Lo de 2º básico + certificado de 2º básico (aprobado) | — |

**[Supuesto]** La copia de cédula del encargado también se exige en básico. En 2º y 3º básico se siguen exigiendo la carta de buena conducta y el diploma de 6º primaria. Para **traslados** se agrega la boleta de calificaciones de la institución anterior (BA-02 §11.2).

El catálogo de documentos y los requisitos por grado son **configurables por ciclo**.

### 3.5. Casos excepcionales

Algunos estudiantes ya inscritos pueden tener pendiente un documento antiguo (por ejemplo, el certificado de 1º primaria estando en 4º). No se modela como excepción en las reglas: se asume que todos deben tener su expediente completo, y el caso excepcional se registra como **anotación especial** pendiente (STU-08), que genera el aviso en el perfil.

---

## 4. Tarifas y cargos

### 4.1. Tarifas del ciclo 2027

| Concepto | Primaria | Básico |
|---|---:|---:|
| Inscripción | Q200 | Q300 |
| Mensualidad | Q190 | Q250 |
| Gastos Generales | Q400 | Q400 |
| Libros | Q455 | Q705 |

Moneda: quetzales (GTQ).

### 4.2. Calendario de cargos

| Concepto | Cantidad | Vencimiento |
|---|---:|---|
| Inscripción | 1 | Último día de febrero. Puede pagarse en enero o en febrero. |
| Mensualidad | 10 (enero a octubre) | Día 15 del mes que cubre. |
| Gastos Generales | 1 | 31 de mayo. Pagos parciales permitidos. |
| Libros | 1 | Fecha de la inscripción. Pagos parciales permitidos hasta la entrega de los libros. |

### 4.3. Reglas

| Código | Regla |
|---|---|
| BIL-01 | Las tarifas se definen **por nivel y por ciclo**. Se pueden modificar al inicio de cada ciclo, o copiar las del ciclo anterior. |
| BIL-02 | Cada cargo conserva el monto vigente cuando se generó. Cambiar tarifas no altera cargos existentes ni los de ciclos pasados. |
| BIL-03 | Los pagos parciales se aceptan en cualquier concepto, incluso en cargos vencidos. |
| BIL-04 | No hay recargo por mora. |
| BIL-05 | El estado de un cargo se calcula: pendiente, parcial, pagado o vencido (fecha vencida con saldo). |
| BIL-06 | Un cargo se puede anular solo por Dirección, con motivo y únicamente si no tiene pagos aplicados. |
| BIL-07 | **[Supuesto]** Inscripción, Libros y Gastos Generales se cobran a todos los tipos de inscripción, incluida la reinscripción. |
| BIL-08 | **[Supuesto]** En un traslado a mitad de ciclo, las mensualidades se generan desde el mes de ingreso. Los demás conceptos se cobran completos. |
| BIL-09 | El sistema no controla la entrega física de los libros. |

### 4.4. Ejemplo de referencia

Totales de un estudiante inscrito en enero, para usar como casos de prueba.

| Nivel | Sin beca | Con beca |
|---|---:|---:|
| Primaria | Q2,955 (200 + 10 × 190 + 400 + 455) | Q1,805 (0 + 10 × 95 + 400 + 455) |
| Básico | Q3,905 (300 + 10 × 250 + 400 + 705) | Q2,355 (0 + 10 × 125 + 400 + 705) |

---

## 5. Becas

La municipalidad otorga un número limitado de becas, que puede cambiar cada ciclo en cuanto a los estudiantes beneficiados.

| Código | Regla |
|---|---|
| SCH-01 | La beca cubre el **100 % de la inscripción** y el **50 % de las mensualidades**. No cubre Gastos Generales ni Libros. |
| SCH-02 | Solo **Dirección** aprueba y registra una beca. |
| SCH-03 | La beca se asigna por estudiante y por ciclo, y vale para el ciclo completo. No queda fija en la ficha del estudiante. |
| SCH-04 | La beca registra su **origen** (municipalidad u otro), quién la aprobó y cuándo. |
| SCH-05 | Hay un número de **cupos** por ciclo y origen. El sistema avisa al exceder el número otorgado, sin impedirlo. |
| SCH-06 | Al registrar una beca, se aplica el descuento a los cargos cubiertos que no estén completamente pagados. Los cargos ya pagados no cambian. |
| SCH-07 | El descuento es un **indicador por cargo** (aplicado o no aplicado). **Administración y Dirección** pueden activarlo o desactivarlo cargo por cargo, con motivo. Cada cambio registra usuario y fecha. No hay reglas automáticas por fechas. |
| SCH-08 | Un cargo con pagos parciales puede cambiar su indicador y el saldo se recalcula. |
| SCH-09 | Un cargo completamente pagado no puede cambiar su indicador. Si hay un error, Dirección anula el pago y se corrige. |
| SCH-10 | El sistema impide activar un descuento si el nuevo monto del cargo quedaría por debajo de lo ya pagado. |
| SCH-11 | **[Supuesto]** Cuando Dirección desactiva la beca de un estudiante, el sistema no recalcula nada solo. Muestra los cargos con descuento aplicado que no están completamente pagados, para que Administración o Dirección seleccionen cuáles pasan a monto completo. |

Los desembolsos de la municipalidad al colegio (monto global, trimestral, que incluye la inscripción y varios meses) **no forman parte de enero**. El primer desembolso se espera después de febrero. Mientras tanto se llevan por fuera del sistema.

---

## 6. Pagos y recibos

### 6.1. Reglas

| Código | Regla |
|---|---|
| PAY-01 | Cada pago pertenece a **un solo estudiante** y genera **un solo recibo**. Si un encargado paga por dos hijos, se registran dos pagos. |
| PAY-02 | Los métodos de pago son efectivo y transferencia bancaria. La estructura permite agregar otros después (04 §4). |
| PAY-03 | Los pagos parciales se aceptan siempre. |
| PAY-04 | El sistema aplica el pago **automáticamente a la deuda más antigua**. Ordena los cargos con saldo por fecha de vencimiento (y, si coinciden, por orden de creación) y continúa con los siguientes hasta agotar el monto. |
| PAY-05 | Un pago puede avanzar a los cargos de los meses siguientes. Se rechaza solo si supera el total pendiente del estudiante. |
| PAY-06 | No se pueden aplicar pagos manualmente a cargos específicos en esta versión. |
| PAY-07 | El pago registra: monto, método, fecha, pagador (por defecto el responsable de pago, editable), usuario que lo registró, y, en transferencias, banco, cuenta y número de referencia. |
| PAY-08 | Cada pago recibe un **número de recibo** correlativo único, sin saltos. |
| PAY-09 | El recibo muestra el pago y los cargos a los que se aplicó cada monto. Es un **comprobante interno**. No es una factura. |
| PAY-10 | Los pagos nunca se eliminan. Se **anulan** con motivo, usuario y fecha. Solo Dirección puede anular. El recibo anulado conserva su número y se muestra como anulado. |
| PAY-11 | El estado de cuenta de un estudiante muestra cargos, descuentos, pagos aplicados y saldo. |
| PAY-12 | La estructura deja prevista la asociación futura con FEL (documento tributario). No se agregan campos de FEL en esta versión, y el recibo interno no debe presentarse como factura certificada. |

### 6.2. Ejemplo de aplicación

Estudiante de primaria sin beca, inscrito el 4 de enero, que paga Q500.

| Orden | Cargo | Vence | Saldo antes | Aplicado |
|---:|---|---|---:|---:|
| 1 | Libros | 4 ene | Q455 | Q455 |
| 2 | Mensualidad enero | 15 ene | Q190 | Q45 |
| — | Mensualidad febrero | 15 feb | Q190 | — |
| — | Inscripción | 28 feb | Q200 | — |

Observación: por la regla PAY-04, la inscripción (vence 28 de febrero) se paga después de las mensualidades de enero y febrero. Ver pendiente P-01.

---

## 7. Caja

Las reglas de caja están en el documento 04 (una caja institucional, apertura y cierre por jornada, efectivo esperado, transferencias separadas). Para el primer desarrollo se precisan estas decisiones:

| Código | Regla |
|---|---|
| CSH-01 | Solo puede haber una sesión de caja abierta a la vez. |
| CSH-02 | Un pago en efectivo solo se puede registrar con una sesión abierta y queda vinculado a ella. Las transferencias no la requieren. |
| CSH-03 | Efectivo esperado = saldo inicial + pagos en efectivo no anulados de la sesión. |
| CSH-04 | Al cerrar se registran el efectivo contado y la diferencia, y se guarda una copia de los totales. Si hay diferencia, la observación es obligatoria. |
| CSH-05 | **[Supuesto]** No se crea una tabla separada de movimientos de caja mientras no existan salidas de efectivo. El vínculo del pago con la sesión evita contarlo dos veces. |
| CSH-06 | **[Supuesto]** Un pago en efectivo de una sesión cerrada solo se puede anular si Dirección reabre la sesión, con motivo y trazabilidad. Se anula y se cierra de nuevo. |

---

## 8. Permisos de este módulo

Según 03, Dirección tiene todos los permisos de Administración (herencia por permisos del grupo; cada cuenta tiene un solo rol, DEC-021). Los docentes y el Administrador del sistema no acceden a estos módulos.

| Operación | Administración | Dirección |
|---|:---:|:---:|
| Crear y modificar estudiantes y encargados | Sí | Sí |
| Crear inscripciones, reinscripciones, reingresos | Sí | Sí |
| Registrar traslado | Sí | Sí |
| Autorizar traslado | No | Sí |
| Marcar documentos recibidos | Sí | Sí |
| Registrar retiro | Sí | Sí |
| Anular inscripción | No | Sí |
| Consultar cargos, pagos y estados de cuenta | Sí | Sí |
| Registrar pagos | Sí | Sí |
| Anular pagos | No | Sí |
| Abrir y cerrar caja | Sí | Sí |
| Reabrir caja | No | Sí |
| Registrar o retirar una beca | No | Sí |
| Activar o desactivar el descuento de un cargo | Sí | Sí |
| Anular un cargo | No | Sí |
| Configurar tarifas y catálogo de documentos **[Supuesto]** | No (solo consulta) | Sí |
| Configurar ciclos, grados y secciones | No | Autoriza; ejecuta el Administrador del sistema (03 §11) |

---

## 9. Trazabilidad

Se conserva usuario, fecha y hora, valor anterior y motivo, cuando corresponde, en:

- Inscripciones y cambios de estado.
- Marcas de documentos recibidos.
- Becas y cambios del indicador de descuento de cada cargo.
- Pagos y su anulación.
- Aperturas, cierres y reaperturas de caja.
- Tarifas y configuración.
- Anotaciones especiales.

---

## 10. Supuestos y pendientes por validar

Cada pendiente tiene un valor por defecto con el que se desarrollará si no se indica otra cosa.

| ID | Tema | Valor por defecto |
|---|---|---|
| P-01 | Orden de aplicación de pagos. Por vencimiento, la inscripción queda después de las mensualidades de enero y febrero. | Por vencimiento. Alternativa: dar prioridad a un orden por concepto (inscripción, libros, mensualidades). |
| P-02 | Retiro con cargos futuros sin pagar. | El sistema ofrece anular los cargos futuros sin pagos, con acción explícita de Dirección. No lo hace solo. |
| P-03 | Documentos en un reingreso. | La misma lista de nuevo ingreso. |
| P-04 | Quién configura tarifas y documentos. | Dirección. |
| P-05 | Cobros a una reinscripción (BIL-07). | Se cobra inscripción, libros y gastos generales. |
| P-06 | Traslado a mitad de ciclo (BIL-08). | Mensualidades desde el mes de ingreso. |
| P-07 | Datos del recibo. | Se requieren nombre, dirección, teléfono y logo del colegio. Formato de número: `R-2027-000001`. |
| P-08 | Cambio de grado entre niveles (ENR-14). | Se anula la inscripción y se crea otra. |
| P-09 | Documento de identificación del encargado. | Se registra como "cédula". Confirmar si se usa DPI. |
| P-10 | Reingreso en el mismo ciclo del retiro. | No contemplado: BA-02 solo define reingreso en un ciclo posterior. |

---

## 11. Fuera de alcance de esta fase

- Desembolsos de la municipalidad y pagos institucionales que se reparten entre varios estudiantes.
- Facturación FEL.
- Recargos por mora y otras becas o descuentos automáticos.
- Control de entrega de libros.
- Expediente físico (estados en custodia, pendiente de entrega, entregado) y repositorio de cuadros SIRE.
- Cambio de sección con fecha efectiva.
- Promoción, repitencia, calificaciones, asistencia y boletas.
- Acceso de padres de familia y estudiantes.
