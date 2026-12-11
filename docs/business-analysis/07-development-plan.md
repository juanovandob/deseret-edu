# Deseret Edu — Plan de desarrollo (primera salida)

**Versión:** 1.0  
**Estado:** Borrador para revisión  
**Fecha:** 9 de diciembre de 2026  
**Ruta sugerida:** `docs/planning/06-development-plan.md`  
**Meta:** módulos de **inscripciones** y **cobros** funcionando en producción el **lunes 4 de enero de 2027**, con margen hasta el 8 de enero.

Este plan reemplaza, para la primera salida, la secuencia de 14 fases en cascada del `master-roadmap.md`. El modelado y el diseño se hacen **justo a tiempo, módulo por módulo**, apoyados en las reglas de negocio ya documentadas (BA-02, 03, 04 y BA-05).

---

## 1. Estado actual

**Documentación:** completa para estas áreas: visión, alcance, ciclo de vida del estudiante, actores y permisos, caja, y reglas de inscripciones y cobros (BA-05).

**Código existente (`accounts`):**

- Modelo `User` personalizado, con nombre y apellido obligatorios y la propiedad `role`.
- `roles.py`: los cuatro roles, `validate_role`, `ROLE_CHOICES` y los conjuntos de permisos por rol (Dirección incluye los de Administración).
- `services.py`: `assign_role`, único punto que cambia el rol de una cuenta.
- Comando `setup_roles`: crea y sincroniza los grupos y sus permisos.
- Admin de usuarios con selector de rol único. El Administrador del sistema no ve cuentas de superusuario, no elimina usuarios y no accede a grupos.
- Pruebas automáticas de roles, modelo, servicio, comando y admin.

**Pendiente en `accounts`:**

| # | Tema | Acción |
|---|---|---|
| 1 | Los permisos `assign_user_roles` y `reset_user_password` existen pero ningún código los exige. | Exigirlos si otro rol recibe `change_user`, o al construir la pantalla propia de gestión de usuarios. |
| 2 | Cada módulo nuevo agrega sus permisos a `ADMINISTRACION_PERMISSIONS` o a `DIRECCION_EXCLUSIVE_PERMISSIONS` en `roles.py`. | Hacerlo junto con el módulo, y ejecutar `setup_roles` tras `migrate`. |
| 3 | Pruebas de permisos por vista. | Agregarlas con cada vista sensible (sección 10). |

---

## 2. Decisiones técnicas

Resuelven parcialmente DEC-P01 y DEC-P02. Se registran en `decision-log.md`.

| Tema | Decisión |
|---|---|
| Arquitectura | Monolito modular en Django. Una app por área. La lógica de negocio vive en `services.py` (una función por caso de uso) y las consultas complejas en `selectors.py`. Las vistas son delgadas. |
| Modelado | DDD pragmático: lenguaje del negocio, invariantes en servicios y restricciones de base de datos. Sin repositorios, bus de eventos ni agregados formales. |
| Frontend | Plantillas de Django + HTMX + Bootstrap 5, sin Node ni proceso de build. Pantallas responsivas, pensadas primero para pantalla pequeña. |
| App instalable | PWA mínima: manifiesto, íconos y HTTPS (sin modo sin conexión). |
| Vue | No se usa en enero. Se evalúa en febrero para los módulos docentes (asistencia y calificaciones), con una API aparte, si HTMX no resulta cómodo en teléfonos y tablets. |
| Base de datos | PostgreSQL. Dinero en `DecimalField`, una sola moneda (GTQ). |
| Auditoría | `django-simple-history` en estudiantes, inscripciones, becas, cargos y configuración. En pagos, inmutabilidad por diseño (estados y anulación). El motivo del cambio se guarda en `history_change_reason`. |
| Permisos | Los roles son grupos de Django. Las vistas comprueban **permisos**, nunca nombres de rol. |
| Pruebas | `pytest-django` y `factory_boy`. Foco en servicios con dinero e inscripciones. |
| Hosting | **DigitalOcean App Platform + PostgreSQL administrado.** Aplicación contenerizada, portable a un VPS (sección 8). |

---

## 3. Alcance de la primera salida

### Debe estar (Must)

| ID | Funcionalidad |
|---|---|
| M-01 | Roles, permisos y login (Dirección, Administración, Docente, Administrador del sistema). |
| M-02 | Estructura académica: niveles, grados, ciclos y secciones. |
| M-03 | Estudiantes, encargados y vínculo (catálogo de encargados, búsqueda por cédula). |
| M-04 | Anotaciones especiales con aviso en el perfil. |
| M-05 | Inscripción: nuevo ingreso, reinscripción, reingreso y traslado, con estados. |
| M-06 | Listado de documentos por inscripción, con marca individual y botón "Marcar todos". |
| M-07 | Retiro y anulación de inscripción. |
| M-08 | Conceptos y tarifas por nivel y ciclo, con copia al nuevo ciclo. |
| M-09 | Generación automática de cargos al inscribir. |
| M-10 | Beca: registro por Dirección, indicador de descuento por cargo, cupos. |
| M-11 | Registro de pagos (efectivo y transferencia) con abono automático a la deuda más antigua. |
| M-12 | Recibo interno numerado e imprimible. |
| M-13 | Estado de cuenta por estudiante. |
| M-14 | Anulación de pagos y de cargos con permiso de Dirección. |
| M-15 | Importación inicial de estudiantes y encargados desde CSV. |
| M-16 | Despliegue en producción, respaldos y prueba de restauración. |

### Debería estar (Should)

| ID | Funcionalidad |
|---|---|
| S-01 | Apertura y cierre de caja, con reapertura por Dirección. |
| S-02 | Reportes: cobros por rango y método, saldos pendientes por grado, matrícula por grado y estado, pendientes de documentos, becas y cupos. Exportación CSV. |
| S-03 | Autorización de traslados por Dirección como paso formal. |

### Podría estar (Could)

| ID | Funcionalidad |
|---|---|
| C-01 | Reinscripción en bloque (se puede suplir con la importación). |
| C-02 | PWA instalable con íconos. |
| C-03 | Pantalla de carga CSV para Administración (en enero se ejecuta como comando). |

### Fuera de enero

Asistencia, calificaciones, boletas, promoción, recuperaciones, observaciones académicas, desembolsos de la municipalidad, FEL, expediente físico, repositorio SIRE, cambio de sección con fecha efectiva y acceso de padres.

---

## 4. Estructura del proyecto

```
accounts/      usuarios, roles, permisos           (existe)
academic/      Level, Grade, Cycle, Section
students/      Student, Guardian, StudentGuardian, SpecialNote
enrollments/   Enrollment, DocumentType, GradeRequirement, EnrollmentDocument
billing/       ChargeConcept, Fee, Charge, Scholarship, Payment,
               PaymentApplication, ReceiptSequence, CashSession
core/          layout, utilidades, comando de importación, healthz
```

**Reglas de dependencia (en una sola dirección):**

`accounts` ← `academic` ← `students` ← `enrollments` ← `billing`

- `billing` puede leer `enrollments`, pero `enrollments` no importa `billing`.
- Para generar cargos al inscribir, `enrollments.services.enroll_student` llama a `billing.services.generate_charges` mediante una función inyectada o una importación local controlada. Es la única excepción y queda documentada en el código.
- La caja (`CashSession`) vive en `billing` porque 04 la define como parte del módulo financiero. Así se evita una dependencia circular con `Payment`.

---

## 5. Modelo de datos

Resumen de entidades y restricciones clave. Los campos de auditoría (`created_at`, `created_by`) se omiten por brevedad.

### 5.1. `academic`

| Entidad | Campos principales | Restricciones |
|---|---|---|
| `Level` | nombre (Primaria, Básico, Preprimaria futura) | — |
| `Grade` | nivel, nombre, orden | único (nivel, orden) |
| `Cycle` | año, inicio, fin, estado | único por año |
| `Section` | ciclo, grado, nombre | único (ciclo, grado, nombre) |

### 5.2. `students`

| Entidad | Campos principales | Restricciones |
|---|---|---|
| `Student` | número de expediente, nombres, apellidos, nacimiento, sexo, dirección, código personal, condiciones médicas, medicamentos | expediente único; código personal único cuando existe |
| `Guardian` | nombres, apellidos, cédula, teléfono principal, teléfonos 2 y 3, correo, lugar de trabajo | cédula única |
| `StudentGuardian` | estudiante, encargado, parentesco, responsable de pago | único (estudiante, encargado) |
| `SpecialNote` | estudiante, texto, pendiente, resuelta por, resuelta el | — |

### 5.3. `enrollments`

| Entidad | Campos principales | Restricciones |
|---|---|---|
| `Enrollment` | estudiante, ciclo, grado, sección (opcional), tipo, estado, fecha de inscripción, fecha de ingreso (traslado), autorizada por y el, datos de retiro, motivo de anulación | único (estudiante, ciclo) cuando estado ≠ anulada; la sección debe pertenecer al mismo ciclo y grado |
| `DocumentType` | nombre, aplica a (todos o solo traslado), activo | — |
| `GradeRequirement` | ciclo, grado, tipo de documento, obligatorio | único (ciclo, grado, documento) |
| `EnrollmentDocument` | inscripción, tipo de documento, obligatorio (copia), recibido, recibido por y el | único (inscripción, documento) |

### 5.4. `billing`

| Entidad | Campos principales | Restricciones |
|---|---|---|
| `ChargeConcept` | código, nombre, tipo, porcentaje de beca (100, 50, 0, 0), activo | — |
| `Fee` | ciclo, nivel, concepto, monto, cantidad de cuotas, regla de vencimiento | único (ciclo, nivel, concepto) |
| `Scholarship` | inscripción (uno a uno), origen, aprobada por y el, activa, motivo de retiro | — |
| `ScholarshipQuota` | ciclo, origen, cupos | único (ciclo, origen) |
| `Charge` | inscripción, concepto, descripción, período, vencimiento, monto base, porcentaje de beca (copia), descuento aplicado, estado (activo o anulado), motivo de anulación | monto ≥ 0 |
| `Payment` | estudiante, monto, método, fecha, pagador, banco, cuenta, referencia, número de recibo, estado (registrado o anulado), motivo y fecha de anulación, sesión de caja (opcional) | monto > 0; número de recibo único; en efectivo, la sesión es obligatoria |
| `PaymentApplication` | pago, cargo, monto | monto > 0 |
| `ReceiptSequence` | año, último número | uno por año; se bloquea con `select_for_update` al asignar |
| `CashSession` | abierta por y el, saldo inicial, estado, cerrada por y el, esperado, contado, diferencia, observaciones | una sola abierta a la vez (restricción condicional) |

**Cálculos (no se guardan):**

- Monto neto de un cargo = monto base − (monto base × porcentaje de beca) cuando el descuento está aplicado.
- Saldo de un cargo = monto neto − suma de aplicaciones de pagos no anulados.
- Estado visible del cargo: pendiente, parcial, pagado o vencido.

---

## 6. Casos de uso (servicios)

Cada uno corre en una transacción y escribe trazabilidad.

| Servicio | Qué hace | Invariantes que protege |
|---|---|---|
| `students.create_student` | Crea el estudiante y vincula encargados (reutiliza por cédula). | Cédula única; advertencia de duplicado por nombre y nacimiento. |
| `enrollments.enroll_student` | Crea la inscripción, copia el listado de documentos, asigna sección si hay una sola y genera los cargos. En reinscripción nace Matriculada. | Una inscripción vigente por ciclo; al menos un encargado; código personal salvo primero primaria. |
| `enrollments.set_document_received` / `mark_all_received` | Marca documentos y recalcula el estado. | Estado Matriculada si y solo si todo lo obligatorio está recibido (y autorizado, en traslados). |
| `enrollments.authorize_transfer` | Dirección autoriza el traslado. | Solo Dirección. |
| `enrollments.withdraw` | Registra el retiro. | Conserva todo lo anterior. |
| `enrollments.annul` | Dirección anula la inscripción y sus cargos. | Sin pagos aplicados; motivo obligatorio. |
| `billing.generate_charges` | Crea cargos según tarifas y calendario. | Montos copiados de la tarifa; mensualidades de enero a octubre. |
| `billing.register_scholarship` | Registra la beca y aplica el descuento a cargos no pagados por completo. | Solo Dirección; aviso al exceder cupos. |
| `billing.set_charge_discount` | Activa o desactiva el descuento de un cargo. | No cambia en cargos pagados por completo; no deja el monto por debajo de lo pagado; motivo obligatorio. |
| `billing.register_payment` | Crea el pago, asigna el número de recibo y aplica el monto a la deuda más antigua. | Monto ≤ total pendiente del estudiante; sesión abierta si es efectivo; suma de aplicaciones = monto del pago. |
| `billing.void_payment` | Anula el pago con motivo. | Solo Dirección; los saldos se recalculan; el número de recibo se conserva. |
| `billing.annul_charge` | Anula un cargo. | Sin pagos aplicados; solo Dirección. |
| `billing.open_cash_session` / `close_cash_session` / `reopen_cash_session` | Gestiona la caja. | Una sola sesión abierta; copia de totales al cerrar. |
| `core.import_students_csv` | Importa estudiantes, encargados e inscripciones, con modo de prueba. | Reporte de errores por fila; nada se guarda si se pide solo validación. |

---

## 7. Permisos

Cada cuenta tiene un solo rol (DEC-021). Dirección incluye todos los permisos de Administración.

Permisos personalizados por módulo. `setup_roles` los asigna a los grupos.

| Permiso | Administración | Dirección |
|---|:---:|:---:|
| `students.manage_student` | Sí | Sí |
| `enrollments.manage_enrollment` | Sí | Sí |
| `enrollments.authorize_transfer` | No | Sí |
| `enrollments.annul_enrollment` | No | Sí |
| `billing.view_billing` | Sí | Sí |
| `billing.register_payment` | Sí | Sí |
| `billing.void_payment` | No | Sí |
| `billing.manage_cash` | Sí | Sí |
| `billing.reopen_cash` | No | Sí |
| `billing.manage_scholarship` | No | Sí |
| `billing.toggle_charge_discount` | Sí | Sí |
| `billing.annul_charge` | No | Sí |
| `billing.manage_fees` (incluye catálogo de documentos) | No | Sí |

Administrador del sistema: gestión de cuentas (`assign_user_roles`, `reset_user_password`) y configuración de ciclos, grados y secciones. Docente: sin acceso a estos módulos.

Cada vista usa `permission_required`. Cada permiso tiene una prueba que comprueba que los otros roles reciben 403.

---

## 8. Despliegue y portabilidad (App Platform ↔ VPS)

Para poder cambiar a un VPS sin reescribir nada:

- **Un solo `Dockerfile`** para producción (gunicorn). App Platform construye desde él.
- **`docker-compose.yml`** para desarrollo local (web + PostgreSQL). Con un `docker-compose.prod.yml` y un proxy (Caddy o nginx), el mismo contenedor corre en un VPS.
- **Configuración solo por variables de entorno:** `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS`, `DATABASE_URL`. Sin rutas ni nombres propios de la plataforma en el código.
- **Archivos estáticos con WhiteNoise.** No hay archivos subidos por usuarios en esta fase, así que no hace falta almacenamiento de objetos.
- **Registros a la salida estándar** y un endpoint `/healthz` para la comprobación de salud.
- **Migraciones como paso previo** al arranque de la nueva versión.
- Ajustes de seguridad en producción: HTTPS forzado, cookies seguras, sesión con expiración.

### Respaldos

1. Respaldo diario automático de la base administrada.
2. **`pg_dump` diario** guardado fuera de la plataforma (almacenamiento de objetos u otro proveedor). Sirve también para migrar a un VPS.
3. **Prueba de restauración** completa antes de la salida. Se repite una vez al mes.

### Entornos

Idealmente dos: pruebas y producción. Si el presupuesto no alcanza, se usa solo producción y se reinicia la base (con respaldo) antes de la carga real.

---

## 9. Plan por semanas

> Las semanas incluyen feriados (24, 25 y 31 de diciembre, y 1 de enero). Se asume dedicación casi completa. Con dedicación parcial, se aplica el orden de recorte de la sección 12.

### Semana 1 · 9 al 15 de diciembre — Definiciones y base

- Subir al repositorio los documentos nuevos y actualizar `decision-log.md`, `project-status.md` y `master-roadmap.md`.
- Configuración por entorno, `Dockerfile`, `docker-compose.yml`, PostgreSQL local, `pytest` y CI mínima.
- `accounts`: arreglos de la sección 1, `setup_roles` con tests, login, logout y cambio de contraseña.
- Diseño base: layout responsivo, navegación según permisos y página de inicio.
- `academic`: modelos, comando de datos iniciales (9 grados, ciclo 2027, una sección por grado) y registro en el admin solo para el Administrador del sistema.
- `students`: modelos, pantallas de listado, detalle y edición, búsqueda, vínculo con encargados con búsqueda por cédula, anotaciones especiales y aviso.
- Primer despliegue en App Platform con base administrada, `/healthz` y respaldo configurado.
- **Hito:** aplicación en línea con login, roles, estudiantes y encargados.

### Semana 2 · 16 al 22 de diciembre — Inscripciones y cargos

- `enrollments`: modelos, catálogo de documentos y requisitos por grado (sembrados con la tabla de BA-05 §3.4).
- Servicios `enroll_student`, marca de documentos, `mark_all_received`, retiro, anulación y autorización de traslado.
- Pantallas: nueva inscripción, lista filtrable (ciclo, grado, estado), detalle con el listado de documentos y el botón "Marcar todos" con HTMX, y perfil del estudiante con aviso.
- `billing` base: conceptos, tarifas 2027 (sembradas con la tabla de BA-05 §4.1), pantalla de tarifas para Dirección y copia al nuevo ciclo.
- `generate_charges` integrado a la inscripción.
- Becas: registro por Dirección, cupos, indicador de descuento por cargo, anulación de cargos.
- **Hito:** inscribir un estudiante de punta a punta y ver sus cargos con y sin beca, con los totales de BA-05 §4.4.

### Semana 3 · 23 al 29 de diciembre — Pagos, recibos y caja

- `register_payment` con abono automático, número de recibo, vista previa de la aplicación antes de confirmar y recibo imprimible.
- Estado de cuenta por estudiante, imprimible.
- Anulación de pagos con permiso de Dirección.
- Caja: apertura, cierre con copia de totales, bloqueo de efectivo sin sesión abierta y reapertura por Dirección.
- Pruebas exhaustivas de dinero (sección 10).
- **29 de diciembre: congelamiento de funciones.** A partir de ahí solo se corrigen errores.
- **Hito:** flujo completo inscripción → cargos → pago → recibo → cierre de caja.

### Semana 4 · 30 de diciembre al 3 de enero — Datos reales y puesta en marcha

- Servicio de importación CSV con modo de prueba y reporte de errores, y plantilla CSV.
- Carga de datos reales en pruebas y luego en producción (ver sección 11).
- Reportes del alcance Should, según capacidad.
- Pruebas de aceptación con el personal del colegio usando datos reales. Solo se corrigen errores.
- Capacitación breve: Administración (inscripciones, pagos, caja) y Dirección (becas, anulaciones, reportes).
- Prueba de restauración de respaldo y lista de verificación de salida.
- **Lunes 4 de enero: salida.** Del 5 al 8 de enero queda como margen para correcciones.

---

## 10. Estrategia de pruebas

**Prioridad absoluta (dinero e inscripciones):**

- Generación de cargos: cantidad, montos y fechas por nivel; totales de BA-05 §4.4 con y sin beca.
- Abono a la deuda más antigua: pagos parciales, varios cargos, desempate por creación, pago que supera el total (rechazo), pago exacto.
- Descuento por cargo: los tres casos de SCH-08, SCH-09 y SCH-10.
- Anulación de pagos: saldos restituidos, recibo conservado.
- Numeración de recibos: sin saltos ni duplicados.
- Caja: efectivo esperado, una sola sesión abierta, bloqueo de efectivo sin sesión, anulación y reapertura.
- Inscripción: estado según documentos, reinscripción sin documentos, restricción de una inscripción vigente por ciclo, código personal por grado.
- Permisos: cada operación sensible devuelve 403 a los roles no autorizados.

**Complementario:** una prueba de flujo de punta a punta por cada pantalla principal. La CI corre todo en cada envío al repositorio.

**Definición de terminado de una función:** tiene pruebas en sus reglas críticas, registra trazabilidad donde corresponde y fue mostrada a un usuario del colegio.

---

## 11. Carga inicial de datos

Es el trabajo con mayor riesgo de retraso fuera del código. El colegio debe preparar en Excel, **desde la semana 1**, una hoja con una fila por estudiante y estas columnas:

| Estudiante | Encargado principal | Inscripción 2027 | Beca |
|---|---|---|---|
| Nombres, apellidos, nacimiento, sexo, dirección, código personal, condiciones médicas, medicamentos | Nombres, apellidos, cédula, parentesco, teléfono principal, teléfonos adicionales, correo, lugar de trabajo, es responsable de pago | Grado 2027, tipo (reinscripción) | Sí o no, origen |

Condiciones a cuidar:

- **Código personal:** debe estar completo para quien cursará un grado distinto de primero primaria en 2027 (STU-01). Es el error más probable de la carga.
- **Cédula del encargado:** una misma persona debe escribirse con la misma cédula en todas sus filas, para vincular a los hermanos.
- Se carga primero en modo de prueba. El reporte de errores se corrige en el Excel y se repite.
- La carga real se ejecuta con **autorización de Dirección** y queda registrada, porque el Administrador del sistema no accede ordinariamente a datos de estudiantes (03 §3.4).
- No se migra historial de ciclos anteriores. Las reinscripciones de 2027 no necesitan documentos (ENR-06).

---

## 12. Riesgos y orden de recorte

| Riesgo | Mitigación |
|---|---|
| Alcance mayor que la capacidad en 4 semanas con feriados. | Línea de corte explícita (abajo). Congelamiento el 29 de diciembre. |
| Datos del colegio incompletos o sucios. | Plantilla desde la semana 1, modo de prueba y reporte de errores. |
| Reglas de cobro con casos no previstos. | Los pendientes P-01 a P-10 de BA-05 tienen valor por defecto. Ajustes manuales con motivo y permiso de Dirección. |
| Errores en dinero. | Pruebas automáticas prioritarias, anulación en vez de borrado, trazabilidad. |
| Despliegue y respaldos sin probar. | Primer despliegue en la semana 1 y prueba de restauración antes de la salida. |
| FEL exigido antes de lo previsto. | Confirmar con el contador. Si es obligatorio desde el primer pago, se factura en la herramienta actual en paralelo y se registra la integración como prioridad inmediata posterior. |
| Datos de menores y pagos. | Roles estrictos, HTTPS, respaldos, sin acceso de familias. |

**Orden de recorte si el tiempo se aprieta** (primero lo que se quita primero):

1. PWA instalable (C-02) y pantalla de carga CSV (C-03).
2. Reportes (S-02), dejando solo cobros por rango y saldos pendientes.
3. Reinscripción en bloque (C-01), que se suple con la importación.
4. Autorización de traslados como paso formal (S-03). Queda un campo "autorizado por".
5. Apertura y cierre de caja (S-01). Queda el reporte de cobros del día.

**No se recorta:** estudiantes, encargados, inscripción, documentos, cargos, becas, pagos, recibos, estado de cuenta, anulaciones, importación, despliegue y respaldos.

---

## 13. Después de la primera salida

Ventanas aproximadas. Se confirman con el calendario real del colegio.

| Etapa | Contenido | Condición de entrada |
|---|---|---|
| Enero–febrero | Correcciones de lo observado en uso. Asignaciones docentes, estructura curricular (cursos base y adicionales, BA-02 §3) y asistencia (reglas por nivel de 03 §6). | Salida estable. La asistencia empieza el primer día de clases, así que hasta entonces se lleva en papel. |
| Febrero–marzo | Evaluación de Vue para el módulo docente. Calificaciones con correcciones autorizadas por Dirección (03 §5). | Resultados del uso de HTMX en teléfonos y tablets. Calendario de bimestres definido. |
| Después de febrero | Desembolsos de la municipalidad: pagador institucional y reparto de un pago entre estudiantes becados. | Fechas y formato del primer desembolso. |
| Mediados de año | Boletas y certificados (anverso y reverso, BA-02 §10), recuperaciones con requisito de asistencia configurable. | Reglas normativas verificadas contra reformas vigentes (BA-02 §14). |
| Septiembre–noviembre | Promoción en bloque e individual, repitencia automática, cierre de ciclo. | Resultados definitivos del ciclo. |
| Según necesidad | Expediente físico (estados), repositorio de cuadros SIRE (W-001), integración con FEL, observaciones académicas, comunicados (V2). | Frecuencia de uso y decisión de Dirección. |

---

## 14. Primeras tareas

1. Confirmar este documento y BA-05, y responder los pendientes P-01 a P-10 que difieran de su valor por defecto.
2. Pedir al colegio: datos del recibo (nombre, dirección, teléfono, logo), y confirmar con el contador si se requiere FEL desde enero.
3. Entregar al colegio la plantilla de datos de la sección 11.
4. Crear la cuenta de DigitalOcean y definir el nombre del dominio o subdominio.
5. Empezar la implementación: `setup_roles` con tests, arreglos de `accounts`, y modelos de `academic`.
