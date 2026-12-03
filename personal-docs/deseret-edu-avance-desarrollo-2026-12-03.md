# Deseret Edu — Registro de avance del desarrollo

**Fecha:** 3 de diciembre de 2026  
**Etapa:** Preparación del entorno y configuración inicial del backend

Este documento resume lo realizado desde la creación del entorno virtual hasta la verificación de la aplicación de usuarios. Su objetivo es servir como referencia para retomar el desarrollo más adelante.

---

## 1. Entorno de desarrollo

Se decidió trabajar con:

- **Sistema principal:** Windows 11.
- **Entorno Linux:** WSL2 con Ubuntu.
- **Editor:** Visual Studio Code conectado a WSL.
- **Ubicación del repositorio:** `/home/juanca/deseret-edu`.
- **Control de versiones:** Git.

El proyecto se mantiene dentro del sistema de archivos de Ubuntu para trabajar directamente desde WSL y evitar mantener copias separadas del repositorio.

### Herramientas verificadas

| Herramienta | Versión o estado |
|---|---|
| Python | 3.14.4 |
| Django | 5.2.20 |
| Node.js | 24.21.0 |
| npm | 11.19.0 |
| Git | 2.53.0 |
| PostgreSQL | Todavía no instalado |

---

## 2. Creación del entorno virtual de Python

Desde la raíz del repositorio se creó un entorno virtual:

```bash
cd ~/deseret-edu
python3 -m venv .venv
```

El entorno virtual permite instalar las dependencias de Deseret Edu de forma aislada, sin modificar las instalaciones de Python del sistema.

Se activó con:

```bash
source .venv/bin/activate
```

Se actualizó `pip` y se instaló la versión elegida de Django:

```bash
python -m pip install --upgrade pip
python -m pip install "Django==5.2.20"
```

### Verificación

Se comprobó la versión de Django:

```bash
python -m django --version
```

Resultado:

```text
5.2.20
```

También se verificó qué intérprete de Python estaba activo:

```bash
which python
```

Resultado:

```text
/home/juanca/deseret-edu/.venv/bin/python
```

Esto confirma que los comandos de Python se ejecutan desde el entorno virtual del proyecto.

---

## 3. Creación del proyecto Django

Se decidió mantener el backend y el futuro frontend separados dentro del repositorio.

Desde la raíz del repositorio se creó el directorio `backend` y se inició allí el proyecto Django:

```bash
mkdir backend
cd backend
python -m django startproject config .
```

El punto final de `startproject config .` indica que Django debe crear los archivos del proyecto en el directorio actual, en lugar de generar otro directorio anidado.

La estructura creada fue:

```text
backend/
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
└── manage.py
```

### Verificación

Se ejecutó:

```bash
python manage.py check
```

Resultado:

```text
System check identified no issues (0 silenced).
```

Django confirmó que la configuración inicial no tenía problemas.

---

## 4. Creación de la aplicación `accounts`

Se decidió crear una aplicación dedicada a las cuentas de usuario y la autenticación.

Desde `backend/` se ejecutó:

```bash
python manage.py startapp accounts
```

Django generó esta estructura:

```text
accounts/
├── migrations/
├── __init__.py
├── admin.py
├── apps.py
├── models.py
├── tests.py
└── views.py
```

En Django, un proyecto puede contener varias aplicaciones. Cada una agrupa una parte funcional del sistema. `accounts` será responsable de las cuentas y la autenticación.

---

## 5. Modelo de usuario personalizado

En `backend/accounts/models.py` se reemplazó el contenido inicial por:

```python
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    """
    Modelo de usuario personalizado de Deseret Edu.

    Hereda los campos y funcionalidades de autenticación
    proporcionados por Django.
    """

    pass
```

Se utiliza `AbstractUser` para aprovechar el sistema de autenticación de Django y poder ampliar el modelo cuando el proyecto lo necesite.

Por ahora, `pass` indica que no se agregan campos adicionales: se conservan los campos heredados de Django, entre ellos:

- `username`: nombre de usuario.
- `password`: contraseña almacenada mediante hash.
- `first_name`: nombres.
- `last_name`: apellidos.
- `email`: correo electrónico.
- `is_active`: indica si la cuenta está activa.
- `is_staff` e `is_superuser`: atributos administrativos propios de Django.

### Decisiones funcionales acordadas

- El inicio de sesión utilizará **nombre de usuario y contraseña**.
- El nombre de usuario será obligatorio y único.
- El correo electrónico podrá quedar vacío; no será necesario para iniciar sesión.
- Se prevé incorporar correos institucionales y funciones relacionadas en el futuro.
- Cada persona tendrá su propia cuenta, aunque pueda tener más de un rol.
- Dirección y el Administrador del sistema podrán restablecer contraseñas.
- Administración no tendrá ese permiso.
- Nadie podrá consultar la contraseña actual de otra persona. Los restablecimientos deberán auditarse sin registrar la contraseña.

El mecanismo de contraseña temporal y el cambio obligatorio al iniciar sesión quedan pendientes de implementación.

---

## 6. Registro de la aplicación y selección del modelo de usuario

En `backend/config/settings.py` se agregó `accounts` a `INSTALLED_APPS`:

```python
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",

    # Aplicaciones de Deseret Edu
    "accounts",
]
```

También se agregó:

```python
AUTH_USER_MODEL = "accounts.User"
```

Esta configuración indica a Django que el modelo de usuario del proyecto será `User`, definido en la aplicación `accounts`, y no el modelo predeterminado.

Es importante configurar el modelo personalizado antes de ejecutar las migraciones iniciales, porque cambiarlo después puede ser complicado y afectar las relaciones de autenticación.

---

## 7. Verificación actual

Después de registrar la aplicación y configurar `AUTH_USER_MODEL`, se ejecutó nuevamente:

```bash
python manage.py check
```

Resultado:

```text
System check identified no issues (0 silenced).
```

**Estado:** la configuración actual de Django pasa la verificación del sistema.

---

## 8. Estado actual del proyecto

La estructura relevante del repositorio es:

```text
deseret-edu/
├── .venv/
├── backend/
│   ├── accounts/
│   │   ├── migrations/
│   │   ├── __init__.py
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── models.py
│   │   ├── tests.py
│   │   └── views.py
│   ├── config/
│   │   ├── __init__.py
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── asgi.py
│   │   └── wsgi.py
│   └── manage.py
├── docs/
├── .gitignore
└── LICENSE
```

El directorio `.venv/` está excluido del control de versiones mediante `.gitignore`.

### Todavía no se ha realizado

- No se han creado ni aplicado migraciones.
- No se ha ejecutado `python manage.py migrate`.
- No se ha instalado Django REST Framework.
- No se ha instalado ni configurado PostgreSQL.
- No se ha creado el frontend Vue.
- No se han implementado los roles y permisos de Deseret Edu.
- No se ha implementado el restablecimiento de contraseñas.

**Importante:** no ejecutar todavía `makemigrations` ni `migrate`. Primero se debe terminar de definir el modelo de usuario y cómo se representarán los roles y permisos.

---

## 9. Próximo paso al retomar

Continuar con el diseño e implementación de los roles y permisos usando las capacidades de Django, considerando las reglas ya acordadas para:

- Dirección.
- Administración.
- Docentes.
- Administrador del sistema.

Una cuenta podrá tener varios roles cuando esté permitido. Dirección y Administrador del sistema serán roles exclusivos.

Después de dejar configurado el modelo de usuario y sus relaciones, se prepararán las primeras migraciones.

---

**Fin del registro de avance.**
