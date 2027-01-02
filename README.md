# Movix

Aplicación de escritorio para la gestión de películas desarrollada con **Python**, **Flet**, **SQLAlchemy 2.0**, **Alembic** y **MySQL** en Docker. Está estructurada con una arquitectura modular por capas (`database`, `models`, `services`, `views`) para mantener desacopladas la interfaz gráfica, la lógica de negocio y la persistencia de datos.

![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white) ![Flet](https://img.shields.io/badge/Flet-Desktop_UI-02569B?logo=flutter&logoColor=white) ![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0-D71F00?logo=sqlalchemy&logoColor=white) ![MySQL](https://img.shields.io/badge/MySQL-Docker-4479A1?logo=mysql&logoColor=white) ![Alembic](https://img.shields.io/badge/Alembic-Migrations-6BA81E)

---

## Características

* **CRUD completo de películas:** listar, agregar, editar y eliminar registros (`título`, `descripción` y `rating` del 1 al 10).
* **Validaciones en formulario:** mensajes de error en línea cuando faltan datos obligatorios o el rating está fuera de rango.
* **Confirmación de eliminación y notificaciones:** diálogo modal (`AlertDialog`) para evitar borrados accidentales y alertas tipo toast (`SnackBar`) tras cada acción.
* **Modo oscuro y claro:** alternancia de tema en tiempo real desde la barra superior.
* **Migraciones versionadas con Alembic:** control de cambios del esquema de base de datos cargando la cadena de conexión dinámicamente desde `.env` (sin exponer credenciales en `alembic.ini`).
* **Soporte completo UTF-8 (`utf8mb4`):** almacenamiento correcto de tildes, `ñ` y caracteres especiales.

---

## Stack tecnológico

| Capa | Tecnología |
| :--- | :--- |
| **Lenguaje** | Python 3.12+ |
| **Interfaz gráfica** | Flet |
| **ORM y driver** | SQLAlchemy 2.0 + PyMySQL |
| **Migraciones** | Alembic |
| **Base de datos** | MySQL (Docker) |
| **Variables de entorno** | `python-dotenv` |

---

## Estructura del proyecto

```text
movix/
├── alembic/
│   ├── versions/            # Migraciones autogeneradas
│   ├── env.py               # Configuración dinámica de DATABASE_URL y Base.metadata
│   └── script.py.mako
├── database/
│   ├── __init__.py
│   ├── database.py          # Engine, SessionLocal y Base de SQLAlchemy
│   └── init.sql             # Script SQL inicial
├── models/
│   ├── __init__.py
│   └── movie.py             # Modelo ORM Movie (tabla movies)
├── services/
│   ├── __init__.py
│   └── movie_service.py     # Operaciones CRUD contra MySQL
├── views/
│   ├── __init__.py
│   ├── components.py        # Encabezado, selector de tema y toast reutilizable
│   ├── movie_form.py        # Formulario reutilizable (crear / editar)
│   └── movies_table.py      # Tabla principal con columna de acciones
├── .env-example             # Plantilla de variables de entorno
├── .gitignore
├── alembic.ini              # Configuración base de Alembic (sin credenciales)
├── main.py                  # Punto de entrada y navegación entre vistas
├── README.md
└── requirements.txt
```

---

## Requisitos previos

* [Python 3.12+](https://www.python.org/downloads/)
* [Docker Desktop](https://www.docker.com/products/docker-desktop/) (o Docker Engine en Linux)
* [Git](https://git-scm.com/)

---

## Instalación y puesta en marcha

### 1. Clonar el repositorio

```bash
git clone https://github.com/the-marquez/movix.git
cd movix
```

### 2. Crear entorno virtual e instalar dependencias

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

**Linux / macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

---

### 3. Levantar MySQL con Docker y crear la base de datos

#### 3.1. Crear e iniciar el contenedor de MySQL

```bash
docker run -d \
  --name mysql_instance \
  -e MYSQL_ROOT_PASSWORD=root \
  -p 3306:3306 \
  mysql:latest
```

> **En Windows (PowerShell en una sola línea):**
>
> ```powershell
> docker run -d --name mysql_instance -e MYSQL_ROOT_PASSWORD=root -p 3306:3306 mysql:latest
> ```

Espera unos segundos a que MySQL termine de inicializar. Puedes verificar que el contenedor esté activo con:

```bash
docker ps
```

#### 3.2. Crear la base de datos `movix_db`

Ejecuta el siguiente comando para crear la base de datos con soporte completo para UTF-8 (`utf8mb4_unicode_ci`):

```bash
docker exec -it mysql_instance mysql -uroot -proot -e "CREATE DATABASE IF NOT EXISTS movix_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
```

Si prefieres entrar a la consola interactiva de MySQL dentro del contenedor:

```bash
docker exec -it mysql_instance mysql -uroot -proot --default-character-set=utf8mb4
```

Y dentro de `mysql>`:

```sql
CREATE DATABASE IF NOT EXISTS movix_db
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

SHOW DATABASES;
EXIT;
```

#### Comandos útiles de Docker para el día a día

```bash
# Detener el contenedor
docker stop mysql_instance

# Volver a iniciar el contenedor después de reiniciar tu equipo
docker start mysql_instance

# Ver los logs de MySQL
docker logs mysql_instance
```

---

### 4. Configurar variables de entorno

Crea un archivo `.env` en la raíz del proyecto tomando como base `.env-example`:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=root
DB_NAME=movix_db
```

---

### 5. Ejecutar las migraciones con Alembic

Con el contenedor de MySQL corriendo y el entorno virtual activo, aplica las migraciones para crear la tabla `movies`:

```bash
alembic upgrade head
```

Esto creará automáticamente las tablas `movies` y `alembic_version` dentro de `movix_db`.

---

## Ejecución de la aplicación

```bash
flet run main.py
```

También puedes iniciarla directamente con Python:

```bash
python main.py
```

---

## Flujo de migraciones en desarrollo

Cada vez que modifiques un modelo existente o agregues uno nuevo en `models/`:

1. Genera una nueva migración:

   ```bash
   alembic revision --autogenerate -m "descripcion_del_cambio"
   ```
2. Revisa el archivo generado dentro de `alembic/versions/` para confirmar que los cambios detectados son correctos.
3. Aplica la migración en MySQL:

   ```bash
   alembic upgrade head
   ```

---

## Capturas de pantalla

<!-- Guarda tus capturas en una carpeta docs/ y descomenta estas líneas --> <!-- ![Vista principal - Modo oscuro](docs/screenshot-dark.png) --> <!-- ![Vista principal - Modo claro](docs/screenshot-light.png) -->

---

## Autor

Desarrollado por **[@the-marquez](https://github.com/the-marquez)**.