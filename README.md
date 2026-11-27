# API de Gestión de Reuniones

Proyecto del Ejercicio 18. API REST construida con Python, FastAPI y PostgreSQL (Neon), organizada por capas. Incluye el CRUD independiente de usuarios exigido en la guía.

## Requisitos
- Python 3.10 o superior
- Cuenta en Neon para PostgreSQL
- Git

## Instalación en Windows PowerShell
```powershell
py -3.12 -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```
Abre `.env` y reemplaza `DATABASE_URL` por la cadena de conexión de Neon. No compartas ni subas ese archivo.

Para probar sin Neon, deja la variable `DATABASE_URL` sin configurar: la aplicación usa SQLite local en `desarrollo.db`.

## Ejecutar
```powershell
uvicorn app.main:app --reload
```
Abre http://127.0.0.1:8000/docs para probar todos los endpoints con Swagger.

## Endpoints de reuniones
| Método | Ruta | Función |
|---|---|---|
| POST | `/reuniones/` | Registrar reunión |
| GET | `/reuniones/` | Listar reuniones |
| GET | `/reuniones/{id}` | Consultar por ID |
| PUT | `/reuniones/{id}` | Actualizar reunión |
| DELETE | `/reuniones/{id}` | Eliminar reunión |
| GET | `/reuniones/?fecha=2026-11-26` | Filtrar por fecha |

Campos: `nombre`, `descripcion`, `lugar`, `fecha` (AAAA-MM-DD), `hora` (HH:MM:SS), `responsable`.

Ejemplo para POST:
```json
{
  "nombre": "Reunión de equipo",
  "descripcion": "Revisión de actividades del proyecto",
  "lugar": "Sala principal",
  "fecha": "2026-11-26",
  "hora": "09:30:00",
  "responsable": "Miguel Moreno"
}
```

## Endpoints de usuarios
| Método | Ruta | Función |
|---|---|---|
| POST | `/usuarios/` | Registrar usuario |
| GET | `/usuarios/` | Listar usuarios |
| GET | `/usuarios/{id}` | Consultar por ID |
| PUT | `/usuarios/{id}` | Actualizar usuario |
| DELETE | `/usuarios/{id}` | Eliminar usuario |

El usuario requiere nombre, correo válido y contraseña de mínimo 8 caracteres. El correo es único. La contraseña se almacena como hash Argon2 y nunca se devuelve en las respuestas. Este módulo no implementa inicio de sesión, de acuerdo con la guía.

## Arquitectura
- `routes`: recibe solicitudes HTTP y define las rutas.
- `services`: contiene reglas y lógica del negocio.
- `repositories`: realiza consultas y cambios en la base de datos.
- `models`: representa las tablas.
- `schemas`: valida los datos recibidos y las respuestas.
- `database`: configura SQLAlchemy y la conexión.

Flujo: Cliente/Swagger → Routes → Services → Repositories → PostgreSQL/Neon. La respuesta vuelve por las mismas capas.

## Neon
1. Crea un proyecto en Neon y abre el panel de conexión.
2. Copia la cadena PostgreSQL con SSL.
3. Pégala en `DATABASE_URL` dentro de `.env`.
4. Ejecuta la API. Las tablas `usuarios` y `reuniones` se crean automáticamente al iniciar.

## GitHub
```powershell
git init
git add .
git commit -m "Crear estructura inicial de la API"
git add .
git commit -m "Implementar CRUD de reuniones"
git add .
git commit -m "Implementar CRUD de usuarios y documentación"
```
Crea un repositorio público vacío en GitHub y sigue las instrucciones que GitHub muestra para conectar el repositorio local y hacer `git push`. Verifica que `.env` no esté incluido.

## Render
- Crea un Web Service y conecta el repositorio GitHub.
- Build Command: `pip install -r requirements.txt`
- Start Command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
- En Environment agrega `DATABASE_URL` con la misma cadena de Neon.
- Cuando termine el despliegue, abre `https://TU-API.onrender.com/docs`.

## Importante
No se incluyen credenciales reales. Debes configurar Neon, GitHub y Render desde tus propias cuentas y comprobar allí el despliegue.
