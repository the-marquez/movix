# Movix

## Base de datos (MySQL con Docker)

1. **Levantar la instancia y crear `movix_db` de una vez:**

```bash
docker run -d --name mysql_instance -e MYSQL_ROOT_PASSWORD=root -e MYSQL_DATABASE=movix_db -p 3306:3306 mysql:latest
```

2. **Crear `movix_db` desde la terminal (si la instancia ya estaba creada):**

```bash
docker exec -i mysql_instance mysql -u root -proot -e "CREATE DATABASE IF NOT EXISTS movix_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
```

3. **Abrir una sesión interactiva en la consola de MySQL:**

```bash
docker exec -it mysql_instance mysql -u root -p
```

> Ingresa la contraseña (`root`) y ejecuta `USE movix_db;` para empezar a consultar la base de datos.

