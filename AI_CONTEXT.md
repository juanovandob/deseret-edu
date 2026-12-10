# AI_CONTEXT.md — Contexto del proyecto Deseret Edu

Este documento resume lo que cualquier asistente de IA necesita saber para trabajar en **Deseret Edu**: qué es el proyecto, qué decisiones están vigentes, cómo está organizado el código, qué ya funciona, qué falta por construir y qué reglas no se deben romper.

---

## 1. Qué es Deseret Edu

**Deseret Edu** es un sistema de gestión escolar diseñado inicialmente para **un colegio específico en Guatemala** (< 100 estudiantes):
- **Niveles actuales:** Primaria (1.° a 6.°) y Ciclo Básico (1.° a 3.°). Preprimaria queda prevista para el futuro.
- **Ciclo escolar:** anual, de enero a octubre.
- **Currículo:** Currículo Nacional Base (CNB) de Guatemala con adaptaciones propias del colegio.
- **Moneda:** Quetzales (`GTQ`), siempre con `DecimalField` (nunca `float`).
- **Idioma y zona horaria:** `LANGUAGE_CODE = "es"`, `TIME_ZONE = "America/Guatemala"`.

### Enfoque y restricciones de alcance
- **NO es un SaaS ni multi-tenant.** No agregar abstracciones multi-colegio, suscripciones ni portales de autoservicio para padres/estudiantes.
- **Meta de primera salida en producción:** **lunes 4 de enero de 2027** (margen de estabilización del 5 al 8 de enero).
- Para esta primera salida, el plan en cascada de 14 fases (`docs/00-project-management/master-roadmap.md`) fue reemplazado por **`docs/business-analysis/07-development-plan.md`**, que prioriza únicamente los módulos necesarios para enero: **inscripciones** y **cobros**, apoyados por cuentas, estructura académica y expedientes.

---

## 2. Mapa de documentación (fuentes de verdad)

| Documento | Qué contiene |
|---|---|
| `docs/business-analysis/07-development-plan.md` | **Plan rector vigente** para la salida de enero 2027 (alcance Must/Should/Could, arquitectura, apps, modelos, servicios, permisos, plan semanal y pruebas). |
| `docs/business-analysis/decision-log.md` | Decisiones aprobadas (`DEC-001` a `DEC-020`) y pendientes (`DEC-P01` a `DEC-P06`). |
| `docs/business-analysis/03-actors-and-permissions.md` | Definición detallada de los 4 actores, matriz de permisos, combinaciones de roles y reglas de auditoría. |
| `docs/business-analysis/04-cash-requeriments.md.md` | Reglas de Caja única (apertura, efectivo vs transferencia, cierre y diferencias). |
| `docs/business-analysis/06-enrollment-and-billing-rules.md` | Reglas de negocio de datos de estudiantes/encargados, inscripciones, documentos, tarifas 2027, becas, pagos y recibos (`BA-05`). |
| `docs/business-analysis/02-student-lifecycle-and-academic-rules.md` | Ciclo de vida del estudiante, promoción, traslados y retiros (`BA-02`). |
| `backend/dependency-management.md` | Flujo de trabajo con `pip-tools` (`.in` → `.txt`). |
| `personal-docs/deseret-edu-avance-desarrollo-2026-12-03.md` | Bitácora histórica de la creación inicial del entorno y de `accounts`. |

---

## 3. Arquitectura técnica y convenciones

### Stack definido
- **Backend:** Django `5.2.x` (monolito modular).
- **Base de datos:** PostgreSQL (driver `psycopg[binary]` v3).
- **Frontend (enero):** Django Templates + HTMX + Bootstrap 5 (sin Node ni paso de build; PWA mínima). Vue se evaluará recién en febrero para módulos docentes si HTMX no resulta cómodo en móviles/tablets.
- **Archivos estáticos:** WhiteNoise (`CompressedStaticFilesStorage`).
- **Auditoría:** `django-simple-history` (en estudiantes, inscripciones, becas, cargos y configuración, guardando motivo en `history_change_reason`). En pagos se usa inmutabilidad por estados (`registrado` / `anulado`), nunca borrado.
- **Pruebas:** `pytest`, `pytest-django`, `factory_boy`.
- **Despliegue:** Contenedor único (`Dockerfile` + `gunicorn`), portable entre DigitalOcean App Platform (+ PostgreSQL administrado) y un VPS. Toda configuración viene por variables de entorno (`.env` en local).

### Estructura modular del backend (`backend/`)
```text
accounts/      usuarios, roles, permisos                  (iniciada)
academic/      Level, Grade, Cycle, Section               (pendiente)
students/      Student, Guardian, StudentGuardian, SpecialNote (pendiente)
enrollments/   Enrollment, DocumentType, GradeRequirement, EnrollmentDocument (pendiente)
billing/       ChargeConcept, Fee, Charge, Scholarship, ScholarshipQuota,
               Payment, PaymentApplication, ReceiptSequence, CashSession (pendiente)
core/          layout base, utilidades, importación CSV, /healthz (pendiente)
```

### Reglas de arquitectura (estrictas)
1. **Dependencias unidireccionales:**
   `accounts` ← `academic` ← `students` ← `enrollments` ← `billing`
   - `billing` puede leer `enrollments`, pero `enrollments` no importa `billing`.
   - Única excepción documentada: `enrollments.services.enroll_student` llama a `billing.services.generate_charges` mediante una función inyectada o una importación local controlada.
   - `CashSession` vive en `billing` para evitar dependencia circular con `Payment`.
2. **Separación de capas por app:**
   - `services.py`: una función por caso de uso, corriendo en transacción (`transaction.atomic`) y protegiendo invariantes + trazabilidad.
   - `selectors.py`: consultas complejas de solo lectura.
   - `views.py`: vistas delgadas (validan entrada HTTP, comprueban permisos y delegan a servicios/selectores).
3. **Permisos por capacidad, nunca por nombre de rol:**
   - Los roles institucionales son `Group` de Django.
   - Las vistas usan `permission_required` (con tests que comprueben respuesta `403` para los roles no autorizados).
4. **Django Admin restringido:**
   - No registrar modelos operativos (estudiantes, inscripciones, cobros, pagos) en el Admin de Django, porque el **Administrador del sistema** no debe acceder ordinariamente a datos de estudiantes ni financieros. El Admin se usa solo para cuentas y configuración académica técnica.

---

## 4. Estado actual del repositorio

### Ya implementado (al 10 de diciembre de 2026)
- **Configuración y entorno:**
  - `backend/config/settings.py`: lee variables de entorno con `python-dotenv` (en dev) y `dj-database-url`; endurecido para producción (`DEBUG=False` por defecto, `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS`, SSL/HSTS cuando `not DEBUG`, WhiteNoise, logging a stdout).
  - `.env` local creado en la raíz (ignorado por `.gitignore`) apuntando a la instancia local de PostgreSQL (`localhost:5432`).
  - Dependencias definidas y bloqueadas con `pip-tools`: `backend/requirements.in`, `backend/requirements.txt`, `backend/requirements-dev.in`, `backend/requirements-dev.txt`.
  - Entorno virtual `.venv/` creado e instalado con las dependencias de desarrollo (Python `3.14.4`).
  - `backend/pytest.ini` configurado y verificado (`14 passed` ejecutando desde `backend/`).
  - `postgres-django-dev/docker-compose.yml` configurado y levantado con PostgreSQL 17 en desarrollo; Django conectado y migrado (19 migraciones aplicadas, `runserver` verificado).
- **App `accounts`:**
  - `backend/accounts/models.py`: modelo personalizado `User(AbstractUser)` (`AUTH_USER_MODEL = "accounts.User"`) con `first_name` y `last_name` (`blank=False`), `REQUIRED_FIELDS = ['first_name', 'last_name']`, y permisos personalizados `assign_user_roles` y `reset_user_password`.
  - `backend/accounts/migrations/0001_initial.py`: migración inicial generada y aplicada en PostgreSQL.
  - `backend/accounts/admin.py`: `UserAdmin` registrado con `CustomUserCreationForm` (solicita `username`, `first_name`, `last_name` y contraseña) y `CustomUserChangeForm`.
  - `backend/accounts/roles.py`: constantes de los 4 roles (`Dirección`, `Administración`, `Docente`, `Administrador del sistema`), `ALLOWED_ROLE_COMBINATIONS` y `validate_role_combination`.
  - `backend/accounts/tests.py`: pruebas parametrizadas de combinaciones de roles y pruebas de registro/formularios de `UserAdmin` (con `@pytest.mark.django_db`).

### Qué falta hacer ahora (prioridad inmediata — Semana 1)
1. **Primer superusuario y cuentas iniciales:**
   - Ejecutar `python backend/manage.py createsuperuser` para crear el usuario administrador inicial y probar creación de cuentas desde `/admin/`.
2. **Cerrar los pendientes detectados en `accounts`** (`07-development-plan.md` §1):
   - Crear `accounts/services.py::assign_roles` y conectar una señal `m2m_changed` sobre `user.groups` para que `validate_role_combination` también aplique desde Django Admin.
   - Crear el comando idempotente `setup_roles` que cree los 4 grupos y asigne sus permisos, con pruebas.
   - Revisar si `REQUIRED_FIELDS` debe incluir `"email"` (sugerido en `07-development-plan.md` §1) o mantenerse sin `email` obligatorio (`personal-docs/deseret-edu-avance-desarrollo-2026-12-03.md`).
   - Implementar login, logout y cambio de contraseña, más pruebas de vistas y permisos (`403`).
3. **Continuar con el resto de la Semana 1:**
   - `core`: layout responsivo (Bootstrap 5 + HTMX), navegación filtrada por permisos, página de inicio y endpoint `/healthz`.
   - `academic`: `Level`, `Grade`, `Cycle`, `Section`, comando idempotente de datos iniciales (Primaria 1.°–6.°, Básico 1.°–3.°, ciclo 2027, una sección por grado) y registro en Admin.
   - `students`: `Student`, `Guardian`, `StudentGuardian`, `SpecialNote`, búsqueda de encargados por cédula y aviso por anotaciones pendientes.
   - `Dockerfile` y primer despliegue de prueba en DigitalOcean App Platform.
4. **Semanas 2 a 4 (resumen):**
   - Semana 2: `enrollments` + `billing` base (tarifas 2027, generación de cargos al inscribir, becas).
   - Semana 3: pagos (abono a deuda más antigua), recibo numerado imprimible, estado de cuenta, anulación por Dirección y Caja (`CashSession`). Congelamiento de funciones el **29 de diciembre**.
   - Semana 4: importación CSV con modo de prueba (`core.import_students_csv`), carga de datos reales, reportes `Should`, pruebas de aceptación, capacitación y prueba de restauración de respaldo.

---

## 5. Lo que queda FUERA de la primera salida (enero 2027)

No implementar por ahora salvo instrucción explícita del usuario:
- Asistencia, calificaciones, boletas, promoción, recuperaciones y observaciones académicas (van después de enero).
- Desembolsos globales de la municipalidad.
- Facturación Electrónica en Línea (FEL) — no agregar campos de FEL todavía.
- Repositorio de documentos escaneados / cuadros SIRE (`wishlist.md`).
- Cambio de sección con fecha efectiva.
- Acceso de padres o estudiantes.
- Integración con Vue o API REST para frontend separado.

---

## 6. Reglas de negocio críticas que la IA debe respetar

### Roles y privacidad
- **4 roles:** `Dirección`, `Administración`, `Docente`, `Administrador del sistema`.
- **Combinación permitida:** únicamente `Administración + Docente`. `Dirección` y `Administrador del sistema` son exclusivos.
- **Dirección** hereda todo lo de Administración + facultades exclusivas: aprobar becas, anular inscripciones/cargos/pagos, autorizar traslados, reabrir caja, gestionar tarifas y catálogo de documentos.
- **Administrador del sistema:** gestiona cuentas (`assign_user_roles`, `reset_user_password`) y estructura técnica (`Cycle`, `Level`, `Grade`, `Section`). **No accede a estudiantes, inscripciones ni cobros.**
- **Docentes:** en enero no operan módulos de inscripciones ni cobros. Además, no deben ver datos económicos ni condiciones médicas (solo medicamentos prescritos cuando existan módulos docentes).

### Inscripciones y estudiantes
- Cédula del encargado única; un encargado se reutiliza para varios hermanos (`StudentGuardian` guarda el parentesco y si es responsable de pago).
- Código personal del estudiante: obligatorio en todos los grados **excepto 1.° primaria**; único cuando existe.
- Máximo una inscripción vigente (estado ≠ `anulada`) por estudiante y ciclo.
- **Estado de matrícula vs pagos:** la inscripción pasa a `Matriculada` cuando **todos los documentos obligatorios están recibidos** (y en traslados, además con autorización de Dirección). Los pagos **no** bloquean ni cambian el estado de matrícula.
- La **reinscripción** no solicita documentos y nace en estado `Matriculada`.
- El listado de documentos de una inscripción es una copia propia generada al crear la inscripción (cambios futuros en `GradeRequirement` no alteran inscripciones existentes).
- **Retiro** conserva historial; **anulación** solo Dirección, con motivo obligatorio y sin pagos aplicados.

### Cobros, becas, pagos y caja
- Los cargos se generan **al crear la inscripción** (no al completarse documentos), copiando el monto de `Fee` vigente. Mensualidades: 10 cuotas (enero a octubre, vencimiento día 15).
- Se aceptan **pagos parciales** siempre, incluso en cargos vencidos. No hay recargo por mora.
- **Un pago, un estudiante, un recibo:** el pago se aplica automáticamente a la deuda más antigua (`PaymentApplication`), sin superar el saldo total pendiente del estudiante.
- **Numeración de recibos:** correlativa por año (`ReceiptSequence`) protegida con `select_for_update()`; si un pago se anula, el número de recibo se conserva.
- **Anulación de pagos y cargos:** solo Dirección, con motivo obligatorio. No existe borrado físico.
- **Becas:** solo Dirección las registra por estudiante y ciclo; cubren **100 % inscripción** y **50 % mensualidades** (no cubren Gastos Generales ni Libros). El descuento es un indicador booleano por cargo editable por Administración/Dirección con motivo, prohibido si el cargo ya está totalmente pagado o si deja el monto neto menor a lo ya pagado.
- **Caja (`CashSession`):** una sola sesión abierta a la vez (restricción condicional en BD). Pagos en **efectivo** exigen sesión abierta; pagos por **transferencia** se registran aparte y no suman al efectivo esperado de caja. Solo Dirección puede reabrir una caja cerrada.

---

## 7. Comandos diarios y trampas conocidas del entorno

### Comandos habituales
```bash
# Activar entorno virtual (desde la raíz ~/deseret-edu)
source .venv/bin/activate

# Instalar dependencias de desarrollo (siempre desde la RAÍZ porque
# backend/requirements-dev.txt referencia `-c backend/requirements.txt`)
pip install -r backend/requirements-dev.txt

# Compilar lockfiles tras editar *.in (desde la RAÍZ)
pip-compile backend/requirements.in -o backend/requirements.txt
pip-compile backend/requirements-dev.in -o backend/requirements-dev.txt

# Verificaciones de Django
python backend/manage.py check

# Correr pruebas (ejecutar dentro de backend/ para que pytest lea backend/pytest.ini)
cd backend && pytest
```

### Trampas conocidas (Gotchas)
1. **Ubicación de `pytest.ini`:** `pytest.ini` vive en `backend/pytest.ini` con `pythonpath = .`. Si corres `pytest` desde la raíz del repo, no detectará las pruebas (`collected 0 items`). Ejecútalo desde `backend/` o con `pytest -c backend/pytest.ini`.
2. **Ruta en `backend/requirements-dev.txt`:** contiene `-c backend/requirements.txt`, por lo que `pip install -r` debe correrse desde la raíz del repo.
3. **Python 3.14 vs doc:** `backend/dependency-management.md` menciona `3.12.x`, pero el `.venv` actual y los lockfiles están generados con **Python `3.14.4`**. Cualquier cambio de versión de Python en Docker requerirá recompilar los `.txt` con `pip-compile`.
4. **Dos archivos `.env`:**
   - Raíz (`.env`, ignorado): configuración de Django (`SECRET_KEY`, `DEBUG`, `DATABASE_URL`, etc.).
   - `postgres-django-dev/.env` (ignorado): variables para `postgres-django-dev/docker-compose.yml`. Asegúrate de que `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB` y `POSTGRES_PORT` coincidan exactamente con el `DATABASE_URL` del `.env` raíz, ya que `postgres-django-dev/.env.example` trae valores de ejemplo genéricos (`postgres` / `laboratorio`).
5. **Pruebas con `@pytest.mark.django_db`:** requieren que el contenedor/servicio PostgreSQL esté activo en `localhost:5432` para crear la base temporal `test_<POSTGRES_DB>`.
6. **No ejecutar `makemigrations` a ciegas:** antes de añadir o cambiar campos en modelos existentes, valida contra `07-development-plan.md` y `BA-05`.
7. **Convenciones de Git:** usar **Conventional Commits** en inglés (`feat(scope): ...`, `chore(scope): ...`, `refactor(scope): ...`, `test(scope): ...`, `docs: ...`). Nunca commitear `.env`, `postgres-django-dev/.env`, `.venv/` ni archivos temporales (como `temporal_instructions.md`).
