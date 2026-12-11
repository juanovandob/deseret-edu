# Deseret Edu — Registro de decisiones

**Versión:** 1.2<br>
**Fecha:** 11 de diciembre de 2026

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

**Estado:** Registrada en Wishlist; no comprometida para el MVP.

**Propuesta:** Conservar copias escaneadas de cuadros oficiales firmados por las autoridades para futuras consultas y reposiciones de papelería.

### DEC-012 — Meta de la primera salida

**Estado:** Aprobada.

**Decisión:** Los módulos de inscripciones y cobros deben estar funcionando en producción en la primera semana de enero de 2027. El resto de los módulos (asistencia, calificaciones, boletas, promoción) se construye después.

**Consecuencias:**

- El plan de 14 fases del `master-roadmap.md` se reemplaza, para esta salida, por `06-development-plan.md`.
- El modelado y el diseño se hacen justo a tiempo, módulo por módulo.

### DEC-013 — Hosting

**Estado:** Aprobada.

**Decisión:** Desplegar en DigitalOcean App Platform con PostgreSQL administrado, manteniendo la aplicación portable a un VPS.

**Consecuencias:**

- Aplicación contenerizada con un solo `Dockerfile`.
- Configuración únicamente por variables de entorno.
- Respaldo adicional con `pg_dump` fuera de la plataforma y prueba de restauración antes de la salida.

### DEC-014 — Tarifas y calendario de cobro del ciclo 2027

**Estado:** Aprobada.

**Decisión:** Las tarifas se definen por nivel y por ciclo, y pueden modificarse al inicio de cada ciclo. Los valores, el calendario de cargos y las reglas de pagos parciales están en BA-05 §4. No hay recargo por mora.

### DEC-015 — Beca municipal

**Estado:** Aprobada.

**Decisión:**

- La beca cubre 100 % de la inscripción y 50 % de las mensualidades.
- La aprueba y registra Dirección, por estudiante y por ciclo.
- El descuento es un indicador por cargo que Administración y Dirección pueden activar o desactivar, sin reglas automáticas por fechas.
- Un cargo completamente pagado no puede cambiar su indicador, y no se puede activar un descuento que deje el monto por debajo de lo ya pagado.

Reglas completas en BA-05 §5.

### DEC-016 — Condiciones de matrícula

**Estado:** Aprobada.

**Decisión:**

- La matrícula pasa a Matriculada cuando todos los documentos requeridos están recibidos. Los pagos no influyen.
- La reinscripción no solicita documentos.
- Cada inscripción lleva su listado de documentos con marca individual y botón "Marcar todos".
- Los casos excepcionales se registran como anotaciones especiales con aviso en el perfil del estudiante.

Documentos por grado en BA-05 §3.4.

### DEC-017 — Pagos y recibos

**Estado:** Aprobada.

**Decisión:**

- Un pago, un estudiante, un recibo.
- Se aceptan pagos parciales siempre.
- El pago se aplica automáticamente a la deuda más antigua.
- Solo se genera un recibo interno como comprobante. La integración con FEL queda para el futuro y no se agregan campos de FEL por ahora.

### DEC-018 — Datos de estudiantes y encargados

**Estado:** Aprobada.

**Decisión:** Catálogo único de encargados vinculados a uno o varios estudiantes (cédula única), con los campos obligatorios y opcionales de BA-05 §2. El estudiante tiene dos campos opcionales independientes: condiciones médicas y medicamentos.

### DEC-019 — Desembolsos de la municipalidad

**Estado:** Aprobada.

**Decisión:** Los desembolsos globales de la municipalidad (por número de alumnos y de meses) no se incluyen en la primera salida. El primer desembolso se espera después de febrero. Mientras tanto se llevan por fuera del sistema. El diseño de aplicaciones de pago deja prevista la ampliación.

### DEC-020 — Arquitectura y frontend de la primera salida

**Estado:** Propuesta; pendiente de confirmación explícita.

**Propuesta:**

- Monolito modular en Django, con lógica en `services.py`.
- Frontend con plantillas de Django, HTMX y Bootstrap, y PWA mínima.
- PostgreSQL.
- Evaluar Vue en febrero para los módulos docentes.

**Motivo:** menor riesgo para la fecha. El uso principal de enero es de Administración y Dirección.

### DEC-021 — Un rol por cuenta

**Estado:** Aprobada.

**Decisión:**

- Cada cuenta de usuario tiene exactamente un rol, representado por un grupo de Django.
- No se permiten combinaciones de roles. Si una persona cumple dos funciones en el colegio, tiene dos cuentas distintas.
- Dirección es un rol independiente. Recibe todos los permisos de Administración más sus permisos exclusivos, mediante la asignación de permisos a su grupo.
- El Administrador del sistema es un rol separado.
- Los roles siguen implementándose con grupos de Django. Se descartó un campo `role` en el modelo `User`, porque obligaría a reimplementar el sistema de permisos sin aportar beneficios a un colegio de este tamaño.

**Consecuencias:**

- Se elimina la combinación Docente + Administración (03 §4.2).
- El rol se asigna únicamente con `accounts.services.assign_role`. En el admin se elige con un selector único.
- Una cuenta sin rol no tiene permisos. Solo el superusuario técnico está exento.
- Para dar de baja una cuenta se usa `is_active=False`; no se le quita el rol.
- Los grupos y sus permisos se sincronizan con `setup_roles`, que se ejecuta después de cada `migrate`.

## Decisiones pendientes

### DEC-P01 — Estructura técnica

**Parcialmente resuelta** por DEC-013 y DEC-020. Falta confirmar DEC-020 y definir la estrategia de pruebas y CI detallada.

### DEC-P02 — Estrategia de modelado

Evaluar y aprobar el uso de DDD pragmático y sus límites. Propuesta en `06-development-plan.md` §2.

### DEC-P03 — Política de cobros

**Resuelta para la primera salida** por DEC-014 a DEC-019. Quedan pendientes los puntos P-01 a P-10 de BA-05 §10, cada uno con un valor por defecto.

### DEC-P04 — Reglas de promoción

Documentar los criterios concretos para aprobar, reprobar, promover y resolver casos especiales. Hay una base normativa en BA-02 §8 y §9.

### DEC-P05 — Requisitos de conservación documental

Determinar los documentos que deben conservarse, sus plazos y las obligaciones aplicables.

### DEC-P06 — Facturación electrónica (FEL)

Confirmar con el contador del colegio si se requiere FEL desde el primer pago. Cuándo y cómo se integra.

## Historial de cambios

| Fecha      | Cambio                                                                                                  |
| ---------- | ------------------------------------------------------------------------------------------------------- |
| 26-11-2026 | Creación inicial del registro.                                                                          |
| 09-12-2026 | Se agregan DEC-012 a DEC-020 y DEC-P06. DEC-P03 queda resuelta. DEC-P01 queda parcialmente resuelta. |
| 11-12-2026 | Se agrega DEC-021 (un rol por cuenta). |
