1. Análisis profundo del proyecto
Contexto y objetivo del producto

Deseret Edu es un sistema de gestión escolar diseñado inicialmente para un colegio específico en Guatemala (< 100 estudiantes; Primaria 1.°–6.° y Ciclo Básico 1.°–3.°, con futura incorporación de Preprimaria, ciclo anual enero–octubre y referencia curricular CNB con adaptaciones). Por decisión vigente (decision-log.md), queda fuera de alcance el enfoque SaaS o multi-tenant.

Aunque master-roadmap.md planteaba un proceso en cascada de 14 fases, 07-development-plan.md lo reemplazó para la primera salida en producción (meta: lunes 4 de enero de 2027, margen del 5 al 8 de enero), priorizando los módulos de inscripciones (enrollments) y cobros (billing) apoyados en accounts, academic, students y core.

Arquitectura técnica definida

Según 07-development-plan.md:

Backend: Monolito modular en Django (accounts ← academic ← students ← enrollments ← billing, más core). La lógica de negocio vive en services.py, las consultas complejas en selectors.py y las vistas se mantienen delgadas.
Base de datos: PostgreSQL (DecimalField en GTQ).
Frontend (primera salida): Plantillas de Django + HTMX + Bootstrap 5 (sin Node ni proceso de build; Vue se evaluará en febrero para módulos docentes).
Auditoría y permisos: django-simple-history, roles implementados como Group de Django y comprobación por permisos (permission_required), nunca por nombre de rol.
Pruebas y despliegue: pytest-django + factory_boy, WhiteNoise para estáticos, variables de entorno y contenerización (Dockerfile / docker-compose.yml) hacia DigitalOcean App Platform + PostgreSQL administrado (portable a VPS).
Estado real del repositorio y brechas detectadas hoy

Tras inspeccionar el código y el entorno WSL (Ubuntu 26.04.1 LTS), el estado en el commit 6dc436b es:

Entorno Python (.venv/) incompleto y sin archivo de dependencias:
Hay Python 3.14.4 con únicamente Django==5.2.20, pytest==9.2.0 y pytest-django==4.14.0 (más sus dependencias base).
No existe requirements.txt ni pyproject.toml.
settings.py importa dj_database_url en la línea 7, usa python-dotenv para leer .env, configura PostgreSQL vía DATABASE_URL y usa whitenoise.storage.CompressedStaticFilesStorage en STORAGES["staticfiles"] incluso con DEBUG=True.
Al ejecutar pytest actualmente falla con ImportError: No module named 'dj_database_url'.
Base de datos PostgreSQL ausente en el entorno:
.env ya está configurado con DATABASE_URL=postgres://deseret:deseret@localhost:5432/deseret, pero en el sistema no están instalados ni postgresql (psql/postgres) ni docker/docker-compose, y no hay nada escuchando en el puerto 5432.
App accounts parcialmente implementada:
models.py define User(AbstractUser) con first_name y last_name (blank=False), REQUIRED_FIELDS = ['first_name', 'last_name'] y permisos personalizados assign_user_roles y reset_user_password.
roles.py define los 4 roles (Dirección, Administración, Docente, Administrador del sistema), ALLOWED_ROLE_COMBINATIONS (solo Administración + Docente combinables) y validate_role_combination.
tests.py prueba únicamente validate_role_combination.
admin.py y views.py están vacíos, y backend/accounts/migrations/ aún no tiene migración inicial.
Nota para crear usuarios: al no estar registrado User en accounts/admin.py, el panel /admin/ todavía no mostrará la sección de usuarios para gestionarlos desde la web (aunque sí podrás crear un superusuario por CLI con createsuperuser y usuarios por shell, o registrar UserAdmin en admin.py).
Detalle menor por alinear luego: deseret-edu-avance-desarrollo-2026-12-03.md indica que email puede quedar vacío, mientras 07-development-plan.md §1 sugiere REQUIRED_FIELDS = ["email", "first_name", "last_name"] (cambiar REQUIRED_FIELDS no afecta la migración SQL de la tabla).
2. Plan de desarrollo (contextualizado a la meta de hoy)

Dentro de la Semana 1 de 07-development-plan.md, el trabajo se divide en dos bloques:

Bloque 1 — Meta de hoy (entorno operativo + Django + PostgreSQL + usuarios)
Dependencias Python: instalar dj-database-url, python-dotenv, psycopg[binary] (driver PostgreSQL v3 compatible con Python 3.14 y Django 5.2) y whitenoise; fijarlas en un requirements.txt (y/o requirements-dev.txt).
Base de datos PostgreSQL local: levantar PostgreSQL (nativo en Ubuntu WSL o vía Docker Compose) con la base deseret y usuario deseret coincidiendo con .env.
Validación y migraciones iniciales: verificar manage.py check, correr pytest, generar la migración inicial de accounts y aplicar migrate.
Arranque de Django y creación de usuarios: levantar runserver, crear un superusuario vía CLI y habilitar el registro de User en admin.py (o crear usuarios de prueba por consola) para confirmar persistencia en PostgreSQL.
Bloque 2 — Continuación inmediata de la Semana 1 (siguiente sesión)
Completar los pendientes de accounts (07-development-plan.md §1): accounts/services.py::assign_roles, señal m2m_changed en user.groups, comando idempotente setup_roles, login/logout y pruebas de permisos.
Crear Dockerfile + docker-compose.yml + endpoint /healthz (core).
Implementar academic (Level, Grade, Cycle, Section) con datos iniciales del ciclo 2027 y continuar con students → enrollments → billing.
3. Instrucciones paso a paso para alcanzar la meta de hoy

Ejecuta los comandos desde la raíz del proyecto (/home/juanca/deseret-edu), salvo donde se indique backend/.

Paso 1: Activar el entorno virtual e instalar dependencias faltantes
bash
cd ~/deseret-edu
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install "dj-database-url>=2.3" "python-dotenv>=1.0" "psycopg[binary]>=3.1.8" "whitenoise>=6.8"

(Opcional recomendado para dejar el proyecto reproducible) Genera un requirements.txt base con las dependencias de ejecución y desarrollo actuales:

bash
python -m pip freeze > requirements.txt
Paso 2: Instalar y configurar PostgreSQL local

Como actualmente no hay Docker ni PostgreSQL en el WSL, la vía más directa para cumplir la meta hoy es instalar PostgreSQL nativo en Ubuntu (coincide con el DATABASE_URL que ya tienes en .env):

Instalar y arrancar el servicio:
bash
sudo apt update
sudo apt install -y postgresql postgresql-contrib
sudo service postgresql start

(Si usas docker más adelante con docker-compose.yml, recuerda detener este servicio local para liberar el puerto 5432.)

Crear el usuario deseret y la base de datos deseret exactamente como figuran en .env:
bash
sudo -u postgres psql -c "CREATE USER deseret WITH PASSWORD 'deseret';"
sudo -u postgres psql -c "CREATE DATABASE deseret OWNER deseret;"
sudo -u postgres psql -c "ALTER USER deseret CREATEDB;"

(El permiso CREATEDB es necesario para que pytest-django pueda crear y destruir la base de pruebas test_deseret.)

Probar la conexión TCP al puerto 5432:
bash
PGPASSWORD=deseret psql -h localhost -U deseret -d deseret -c "SELECT version();"

Alternativa si prefieres usar Docker desde ya: habilita la integración WSL2 en Docker Desktop (en Windows), crea un docker-compose.yml con un servicio db (postgres:17-alpine) mapeando 5432:5432 y usando POSTGRES_DB, POSTGRES_USER y POSTGRES_PASSWORD del .env, y levántalo con docker compose up -d db.

Paso 3: Verificar la configuración de Django y correr las pruebas
bash
cd ~/deseret-edu/backend
python manage.py check

Resultado esperado: System check identified no issues (0 silenced).

Luego regresa a la raíz (donde vive pytest.ini) y ejecuta los tests actuales:

bash
cd ~/deseret-edu
pytest

Deberían pasar los tests parametrizados de validate_role_combination en tests.py.

Paso 4: Crear las migraciones iniciales y migrar PostgreSQL

Antes de correr makemigrations, confirma que estás conforme con los campos actuales de User en models.py (AbstractUser + first_name y last_name obligatorios + permisos assign_user_roles y reset_user_password).

bash
cd ~/deseret-edu/backend
python manage.py makemigrations accounts
python manage.py migrate

Esto creará backend/accounts/migrations/0001_initial.py y generará todas las tablas de Django (accounts_user, auth_group, django_session, django_admin_log, etc.) en PostgreSQL.

Paso 5: Crear el primer usuario (superusuario) y probar el servidor
Crea el superusuario técnico desde la terminal (te pedirá username, first_name, last_name y contraseña):
bash
cd ~/deseret-edu/backend
python manage.py createsuperuser
Levanta el servidor de desarrollo de Django:
bash
python manage.py runserver
Abre en tu navegador:
http://127.0.0.1:8000/admin/
Inicia sesión con el superusuario que acabas de crear.
Paso 6: Crear usuarios adicionales (dos formas)
Opción A — Desde el Admin web (recomendada para verlo en pantalla): registra User en backend/accounts/admin.py usando django.contrib.auth.admin.UserAdmin (configurando fieldsets y add_fieldsets para incluir first_name y last_name si deseas editarlos al crear). Con eso aparecerá Users dentro de /admin/ para crear cuentas con interfaz gráfica.
Opción B — Desde la consola de Django (sin tocar código aún):
bash
cd ~/deseret-edu/backend
python manage.py shell
python
from accounts.models import User
User.objects.create_user(
    username="direccion1",
    password="TuPasswordSeguro123!",
    first_name="Ana",
    last_name="López",
)

Para verificar que quedó guardado en PostgreSQL:

python
list(User.objects.values("id", "username", "first_name", "last_name", "is_superuser"))

