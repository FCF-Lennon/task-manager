# 📋 Task Manager

Sistema de gestión de tareas con autenticación JWT. Permite crear tableros, organizar tareas por estado y gestionar usuarios. Proyecto fullstack desarrollado como parte de mi portafolio profesional.

---

## 🚀 Tecnologías

**Backend**
- Python 3.12 + FastAPI
- SQLAlchemy 2.0 + Alembic
- PostgreSQL 16
- Autenticación JWT con OAuth2

**Frontend**
- React 18 + Vite
- Axios

**Infraestructura**
- Docker + Docker Compose

---

## ⚙️ Instalación y uso local

### Requisitos previos
- Python 3.12+
- Docker Desktop
- Node.js 18+

### 1. Clonar el repositorio
```bash
git clone https://github.com/TU_USUARIO/task-manager
cd task-manager
```

### 2. Configurar variables de entorno
```bash
cd backend
copy .env.example .env
# Edita .env con tus credenciales
```

### 3. Levantar la base de datos
```bash
docker run --name taskdb -e POSTGRES_USER=admin -e POSTGRES_PASSWORD=secret -e POSTGRES_DB=taskmanager -p 5432:5432 -d postgres:16
```

### 4. Instalar dependencias e iniciar el backend
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### 5. Documentación de la API
Una vez corriendo, abre en tu navegador:
```
http://localhost:8000/docs
```

---

## 📁 Estructura del proyecto

```
task-manager/
├── backend/
│   ├── app/
│   │   ├── api/routes/     # Endpoints: auth, boards, tasks
│   │   ├── core/           # Configuración y seguridad JWT
│   │   ├── db/             # Sesión y base de SQLAlchemy
│   │   ├── models/         # Modelos: User, Board, Task
│   │   ├── schemas/        # Schemas Pydantic
│   │   ├── services/       # Lógica de negocio
│   │   └── main.py         # Entrada de la aplicación
│   ├── tests/
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/               # React + Vite (en desarrollo)
├── docker-compose.yml
└── README.md
```

---

## 🗺️ Estado del proyecto

- [x] Estructura base del proyecto
- [x] Conexión a PostgreSQL con SQLAlchemy
- [x] Configuración de FastAPI con CORS
- [ ] Modelos: User, Board, Task
- [ ] Autenticación JWT (registro y login)
- [ ] CRUD de tableros
- [ ] CRUD de tareas
- [ ] Frontend con React
- [ ] Despliegue en Railway + Vercel

---

## 👤 Autor

**Felipe Carrasco Farfán**
- GitHub: [@FCF-Lennon](https://github.com/FCF-Lennon)
- LinkedIn: [pipedev](https://www.linkedin.com/in/felipe-carrasco-farfan/)
