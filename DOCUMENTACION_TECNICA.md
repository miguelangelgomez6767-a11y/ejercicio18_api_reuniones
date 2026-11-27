# Documentación técnica — Ejercicio 18

## 1. Nombre y descripción
API de Gestión de Reuniones. Permite administrar las reuniones de una organización y consultar las reuniones de una fecha específica.

## 2. Objetivo
Construir una API REST con FastAPI y PostgreSQL que permita realizar operaciones CRUD sobre reuniones y usuarios.

## 3. Módulos
- Reuniones: registro, consulta general, consulta por ID, actualización, eliminación y filtro por fecha.
- Usuarios: registro, consulta general, consulta por ID, actualización y eliminación.
- Base de datos: conexión mediante SQLAlchemy a PostgreSQL alojado en Neon.

## 4. Arquitectura por capas
```text
             Cliente / Swagger
                    |
                  Routes
              /           \
       usuarios.py      reuniones.py
              \           /
                  Services
              /           \
       usuario_service  reunion_service
              \           /
                Repositories
              /           \
      usuario_repository reunion_repository
                    |
                  Models
                    |
             Database / Neon
```
Schemas valida los datos de entrada y salida antes de que lleguen a la lógica de las rutas.

## 5. Responsabilidad de las capas
- Routes: define endpoints y recibe las solicitudes.
- Services: aplica reglas del negocio, valida existencia y correo duplicado, y genera hash de contraseña.
- Repositories: ejecuta consultas SQL mediante SQLAlchemy.
- Models: representa las tablas relacionales.
- Schemas: valida tipos, formatos y campos obligatorios.
- Database: crea el motor, sesiones y conexión a PostgreSQL.

## 6. Tablas y campos
**usuarios**
| Campo | Tipo | Descripción |
|---|---|---|
| id | INTEGER | Llave primaria |
| nombre | VARCHAR(120) | Nombre completo |
| correo | VARCHAR(150) | Correo único |
| password_hash | VARCHAR(255) | Contraseña protegida con Argon2 |

**reuniones**
| Campo | Tipo | Descripción |
|---|---|---|
| id | INTEGER | Llave primaria |
| nombre | VARCHAR(150) | Nombre de la reunión |
| descripcion | TEXT | Detalle |
| lugar | VARCHAR(150) | Lugar |
| fecha | DATE | Fecha |
| hora | TIME | Hora |
| responsable | VARCHAR(120) | Persona responsable |

No se crean relaciones entre las dos tablas, tal como indica la guía.

## 7. Endpoints
**Reuniones:** POST/GET `/reuniones/`, GET/PUT/DELETE `/reuniones/{id}` y filtro GET `/reuniones/?fecha=AAAA-MM-DD`.

**Usuarios:** POST/GET `/usuarios/`, GET/PUT/DELETE `/usuarios/{id}`.

## 8. Códigos HTTP
- 200: consulta, actualización o eliminación exitosa.
- 201: registro creado.
- 404: registro no encontrado.
- 409: correo duplicado.
- 422: datos enviados no válidos.

## 9. Conexión con Neon
La URL de conexión se lee desde `DATABASE_URL`, una variable de entorno. El archivo `.env` se mantiene local y no se publica. En Render se configura la misma variable desde el panel Environment.

## 10. Pruebas en Swagger
Abrir `/docs`, ejecutar POST para crear, GET para listar y consultar por ID, PUT para modificar, filtrar reuniones por fecha y DELETE para eliminar. Tomar capturas de las respuestas exitosas y de los errores 404/409/422.

## 11. Despliegue
En Render se conecta el repositorio de GitHub, se instala `requirements.txt`, se ejecuta Uvicorn y se configura `DATABASE_URL`. Adjuntar captura del servicio activo y de la dirección `/docs`.

## 12. Repositorio
Pegar aquí el enlace público del repositorio GitHub una vez creado.

## 13. Evidencias pendientes
Agregar capturas reales de Swagger, Neon, GitHub y Render después de ejecutar y desplegar el proyecto. No deben reemplazarse por imágenes simuladas.
