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
| `docs/business-analysis/decision-log.md` | Registro vigente: decisiones aprobadas (`DEC-001` a `DEC-021`) y pendientes (`DEC-P01` a `DEC-P06`). |
| `docs/business-analysis/03-actors-and-permissions.md` | Definición de los 4 roles, permisos por actor y reglas de auditoría; cada cuenta tiene un solo rol. |
| `docs/business-analysis/04-cash-requeriments.md.md` | Reglas de Caja única (apertura, efectivo vs transferencia, cierre y diferencias). |
| `docs/business-analysis/06-enrollment-and-billing-rules.md` | Reglas de negocio de datos de estudiantes/encargados, inscripciones, documentos, tarifas 2027, becas, pagos y recibos (`BA-05`). |
| `docs/business-analysis/05-student-records-and-enrollment.md` | Reglas de datos y ciclo de vida de estudiantes e inscripciones. |
| `docs/business-analysis/02-student-lifecycle-and-academic-rules.md` | Ciclo de vida del estudiante, promoción, traslados y retiros (`BA-02`). |
| `docs/00-project-management/decision-log.md` | Copia anterior del registro de decisiones; el registro vigente está en `docs/business-analysis/decision-log.md`. |
| `backend/dependency-management.md` | Flujo de trabajo con `pip-tools` (`.in` → `.txt`). |
| `personal-docs/deseret-edu-avance-desarrollo-2026-12-03.md` | Bitácora histórica de la creación inicial del entorno y de `accounts`. |

Decisiones recientes: DEC-012 fija la meta de enero; DEC-013 el hosting; DEC-014 a DEC-019 las tarifas, beca, matrícula, pagos, datos y desembolsos municipales; DEC-020 propone arquitectura y frontend, pendiente de confirmación; DEC-021 establece un rol por cuenta. Consultar el registro vigente para los detalles.

---

## 3. Arquitectura técnica y convenciones

### Stack definido
- **Backend:** Django `5.2.x` (monolito modular).
- **Base de datos:** PostgreSQL (driver `psycopg[binary]` v3).
- **Frontend:** propuesta DEC-020 pendiente de confirmación: Django Templates + HTMX + Bootstrap 5, sin Node ni paso de build; PWA mínima. Vue se evaluará en febrero para módulos docentes si HTMX no resulta cómodo en móviles/tablets.
- **Archivos estáticos:** WhiteNoise (`CompressedStaticFilesStorage`).
- **Auditoría:** `django-simple-history` (en estudiantes, inscripciones, becas, cargos y configuración, guardando motivo en `history_change_reason`). En pagos se usa inmutabilidad por estados (`registrado` / `anulado`), nunca borrado.
- **Pruebas:** `pytest`, `pytest-django`, `factory_boy`.
- **Hosting:** DEC-013 aprobó DigitalOcean App Platform con PostgreSQL administrado; la aplicación debe ser contenerizada y portable a un VPS. El `Dockerfile` y el compose de la aplicación están pendientes; solo existe `postgres-django-dev/docker-compose.yml` para PostgreSQL local.
- **Configuración:** únicamente por variables de entorno (`SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS`, `DATABASE_URL`). En desarrollo se leen desde `.env` en la raíz.
- **Zona horaria:** `America/Guatemala`; para fechas locales usar `timezone.localdate()`, nunca `date.today()`.
- **Dependencias:** `pip-tools`; editar `backend/requirements.in` y `backend/requirements-dev.in`, y compilar los `.txt` correspondientes.

### Estructura modular del backend (`backend/`)
```text
accounts/      usuarios, roles, permisos                  (implementada)
academic/      Level, Grade, Cycle, Section               (pendiente)
students/      Student, Guardian, StudentGuardian, SpecialNote (pendiente)
enrollments/   Enrollment, DocumentType, GradeRequirement, EnrollmentDocument (pendiente)
billing/       ChargeConcept, Fee, Charge, Scholarship, ScholarshipQuota,
               Payment, PaymentApplication, ReceiptSequence, CashSession (pendiente)
core/          layout base, utilidades, importación CSV, /healthz (pendiente)
```

En el repositorio actualmente existen `accounts/` y `config/`; las demás apps del esquema están pendientes.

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
5. **Idioma y pruebas:**
   - Código, nombres y comentarios en inglés; mensajes al usuario y documentación en español.
   - Tests por app dentro de `tests/` (`test_*.py`), ejecutados desde `backend/` con `pytest -v`. Toda regla de dinero o inscripciones requiere tests; cada permiso sensible debe tener un test que confirme `403` para roles no autorizados.
   - Una migración aplicada nunca se edita; no crear migraciones salvo que la tarea lo pida. Versionar siempre las migraciones en Git.

---

## 4. Estado actual del repositorio

### Ya implementado (al 11 de diciembre de 2026)
- **Configuración y entorno:**
  - `backend/config/settings.py`: configuración por entorno con `python-dotenv` en desarrollo y `dj-database-url`; Django 5.2.20, PostgreSQL, zona horaria `America/Guatemala`, `DEBUG=False` por defecto, hosts/orígenes y medidas de producción.
  - Los archivos `.env` están presentes en la raíz y `postgres-django-dev/`; contienen configuración local y no se deben incluir en Git.
  - Los cuatro archivos de dependencias existen en `backend/`: `requirements.in`, `requirements-dev.in`, `requirements.txt` y `requirements-dev.txt`.
  - `.venv/` usa Python 3.14.4. `backend/pytest.ini` está configurado; la suite pasó con 75 tests desde `backend/`.
  - `postgres-django-dev/docker-compose.yml` existe para PostgreSQL local. La conexión funciona y las migraciones están aplicadas.
- **App `accounts`:**
  - `User(AbstractUser)` (`AUTH_USER_MODEL = "accounts.User"`), nombres (`verbose_name="nombres"`) y apellidos (`verbose_name="apellidos"`) obligatorios, `REQUIRED_FIELDS = ["first_name", "last_name"]`, y permisos `assign_user_roles` y `reset_user_password`. `accounts/migrations/0001_initial.py` y `0002_user_name_labels.py` están aplicadas.
  - `roles.py` define cuatro roles, `ROLE_CHOICES`, `validate_role` y `ROLE_PERMISSIONS`; Dirección hereda por unión los permisos de Administración.
  - Cada cuenta tiene exactamente un grupo/rol. `User.role` devuelve el rol único válido o `None`; el único cambio de rol admitido es `accounts.services.assign_role`.
  - `setup_roles` crea/sincroniza los cuatro grupos y sus permisos; ejecutarlo después de cada `migrate`. Cada módulo agrega permisos a `ADMINISTRACION_PERMISSIONS` o `DIRECCION_EXCLUSIVE_PERMISSIONS`, nunca directamente a `DIRECCION_PERMISSIONS`.
  - Admin de cuentas con selector único: el Administrador del sistema no ve superusuarios, no elimina usuarios ni accede al admin de grupos. Los modelos operativos no se registran en el admin.
  - Tests en `backend/accounts/tests/` cubren roles, modelo, servicio, comando y admin.
  - Pendiente: exigir `assign_user_roles` y `reset_user_password` si otro rol recibe `change_user` o al crear una pantalla propia de gestión de usuarios.

### Siguiente trabajo (según `docs/business-analysis/07-development-plan.md`)
1. `core`: layout responsivo, login/logout, inicio con navegación por permisos y `/healthz`.
2. `academic`: niveles, grados, ciclo y secciones con datos iniciales.
3. `students`: estudiantes, encargados y anotaciones especiales.
4. Preparar `Dockerfile` y primer despliegue en App Platform.
5. Después, implementar `enrollments` y `billing` según el plan.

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
- **Un rol por cuenta:** cada cuenta pertenece a un único grupo; si una persona cumple dos funciones, tiene cuentas distintas.
- **Dirección:** su grupo recibe todos los permisos de Administración más sus permisos exclusivos.
- El rol se cambia únicamente mediante `accounts.services.assign_role`; no modificar grupos a mano. `setup_roles` sincroniza los permisos definidos en `accounts/roles.py`.
- **Dirección** hereda todo lo de Administración + facultades exclusivas: aprobar becas, anular inscripciones/cargos/pagos, autorizar traslados, reabrir caja, gestionar tarifas y catálogo de documentos.
- **Administrador del sistema:** gestiona cuentas (`assign_user_roles`, `reset_user_password`) y estructura técnica (`Cycle`, `Level`, `Grade`, `Section`). **No accede a estudiantes, inscripciones ni cobros.**
- **Superusuario técnico:** puede quedar sin rol; es la única excepción. Para dar de baja una cuenta se usa `is_active=False`, no se quita el rol.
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

# Verificaciones y desarrollo (desde backend/)
cd backend
pytest -v
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py migrate
python manage.py setup_roles
python manage.py runserver
```

### Trampas conocidas (Gotchas)
1. **Ubicación de `pytest.ini`:** `pytest.ini` vive en `backend/pytest.ini` con `pythonpath = .`. Si corres `pytest` desde la raíz del repo, no detectará las pruebas (`collected 0 items`). Ejecútalo desde `backend/` o con `pytest -c backend/pytest.ini`.
2. **Ruta en `backend/requirements-dev.txt`:** contiene `-c backend/requirements.txt`, por lo que `pip install -r` debe correrse desde la raíz del repo.
3. **Python 3.14 vs doc:** `backend/dependency-management.md` menciona `3.12.x`, pero el `.venv` actual y los lockfiles están generados con **Python `3.14.4`**. Cualquier cambio de versión de Python en Docker requerirá recompilar los `.txt` con `pip-compile`.
4. **Dos archivos `.env`:**
   - Raíz (`.env`, ignorado): configuración de Django (`SECRET_KEY`, `DEBUG`, `DATABASE_URL`, etc.).
   - `postgres-django-dev/.env` (ignorado): variables para `postgres-django-dev/docker-compose.yml`. Asegúrate de que `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB` y `POSTGRES_PORT` coincidan exactamente con el `DATABASE_URL` del `.env` raíz, ya que `postgres-django-dev/.env.example` trae valores de ejemplo genéricos (`postgres` / `laboratorio`).
5. **Pruebas con `@pytest.mark.django_db`:** requieren que el contenedor/servicio PostgreSQL esté activo en `localhost:5432` para crear la base temporal `test_<POSTGRES_DB>`.
6. **No ejecutar `makemigrations` a ciegas:** antes de añadir o cambiar campos en modelos existentes, valida contra `docs/business-analysis/07-development-plan.md` y `docs/business-analysis/06-enrollment-and-billing-rules.md` (identificador BA-05).
7. **Convenciones de Git:** usar **Conventional Commits** en inglés (`feat(scope): ...`, `chore(scope): ...`, `refactor(scope): ...`, `test(scope): ...`, `docs: ...`). Nunca commitear `.env`, `postgres-django-dev/.env`, `.venv/` ni archivos temporales (como `temporal_instructions.md`).
8. **Flujo de trabajo:** trabajar en tareas pequeñas y verificar los cambios; no modificar archivos fuera del alcance ni crear migraciones si no se solicitan. Si el enunciado contradice el repositorio o es ambiguo, detenerse y preguntar. Al terminar, resumir archivos creados, modificados y eliminados, y reportar `pytest -v`, `manage.py check` y `makemigrations --check --dry-run`.
