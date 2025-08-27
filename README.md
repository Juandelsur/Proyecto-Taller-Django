# Sistema de Gestión de Taller Mecánico

Este proyecto es una aplicación web desarrollada en Django para la gestión de un taller mecánico. Permite administrar mecánicos, vehículos y procedimientos de mantenimiento.

## 📋 Descripción del Proyecto

El sistema permite gestionar las siguientes entidades:

### Entidades Principales

- **Mecánico**: Profesionales que realizan los procedimientos
  - Nombre
  - Contacto
  - Especialidad

- **Vehículo**: Automóviles que reciben mantenimiento
  - Patente (única)
  - Modelo
  - Año
  - Dueño

- **Procedimiento**: Trabajos realizados en el taller
  - Nombre
  - Descripción
  - Mecánico asignado
  - Vehículo intervenido

### Relaciones

- Un **Procedimiento** es realizado por un **Mecánico**
- Un **Procedimiento** se realiza sobre un **Vehículo**

## 🛠️ Tecnologías Utilizadas

- **Python 3.x**
- **Django 5.2.5**
- **SQLite** (base de datos)
- **HTML/CSS** (templates)

## 📦 Dependencias

```
asgiref==3.9.1
Django==5.2.5
sqlparse==0.5.3
```

## 🚀 Instalación y Configuración

### Prerrequisitos

- Python 3.x instalado
- pip (gestor de paquetes de Python)

### Pasos de Instalación

1. **Clonar o descargar el proyecto**
   ```bash
   cd proyectoTaller
   ```

2. **Crear un entorno virtual**
   ```bash
   python -m venv venv
   ```

3. **Activar el entorno virtual**
   
   En Windows:
   ```bash
   venv\Scripts\activate
   ```
   
   En macOS/Linux:
   ```bash
   source venv/bin/activate
   ```

4. **Instalar las dependencias**
   ```bash
   pip install Django==5.2.5
   ```

5. **Aplicar las migraciones**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Crear un superusuario (opcional)**
   ```bash
   python manage.py createsuperuser
   ```

7. **Ejecutar el servidor de desarrollo**
   ```bash
   python manage.py runserver
   ```

8. **Acceder a la aplicación**
   - Aplicación principal: http://127.0.0.1:8000/
   - Panel de administración: http://127.0.0.1:8000/admin/

## 📁 Estructura del Proyecto

```
proyectoTaller/
├── backend/                 # Configuración principal del proyecto Django
│   ├── __init__.py
│   ├── settings.py         # Configuraciones del proyecto
│   ├── urls.py            # URLs principales
│   ├── wsgi.py            # Configuración WSGI
│   └── asgi.py            # Configuración ASGI
├── taller/                 # Aplicación principal
│   ├── models.py          # Modelos de datos
│   ├── views.py           # Vistas de la aplicación
│   ├── urls.py            # URLs de la aplicación
│   ├── admin.py           # Configuración del admin
│   ├── templates/         # Plantillas HTML
│   │   └── taller/
│   │       ├── mecanicos_list.html
│   │       ├── vehiculos_list.html
│   │       └── procedimientos_list.html
│   └── migrations/        # Migraciones de la base de datos
├── manage.py              # Script de gestión de Django
├── db.sqlite3            # Base de datos SQLite
└── README.md             # Este archivo
```

## 🎯 Funcionalidades

### Panel de Administración
- Gestión completa de mecánicos, vehículos y procedimientos
- Interfaz intuitiva para crear, editar y eliminar registros
- Validación de datos (ej: patente única para vehículos)

### Vistas Públicas
- Lista de mecánicos
- Lista de vehículos
- Lista de procedimientos

## 🔧 Uso del Sistema

### Agregar Datos de Prueba

1. Accede al panel de administración: http://127.0.0.1:8000/admin/
2. Inicia sesión con tu superusuario
3. Agrega mecánicos, vehículos y procedimientos de prueba

### Navegar por la Aplicación

- **Mecánicos**: Visualiza todos los mecánicos registrados
- **Vehículos**: Lista de vehículos con sus datos
- **Procedimientos**: Procedimientos realizados con mecánico y vehículo asignado

## 🧪 Testing

Para ejecutar las pruebas del proyecto:

```bash
python manage.py test
```

## 📝 Notas de Desarrollo

Este proyecto fue desarrollado siguiendo las mejores prácticas de Django:

1. ✅ Creación del proyecto y aplicación
2. ✅ Definición de modelos con relaciones apropiadas
3. ✅ Implementación de migraciones
4. ✅ Configuración del Django Admin
5. ✅ Implementación de vistas y plantillas
6. ✅ Datos de prueba y testing

## 🤝 Contribución

Este es un proyecto educativo desarrollado como parte de un taller de Django. Las contribuciones son bienvenidas para mejorar la funcionalidad y agregar nuevas características.

## 📄 Licencia

Este proyecto es de uso educativo y está disponible bajo los términos que considere apropiados el instructor del curso.

---

**Desarrollado como parte del Taller de Django** 🐍
