# Gestor de Tareas Colaborativo

Sistema colaborativo de gestión de tareas desarrollado con Python y Django.

## Objetivo

Permitir registrar usuarios, asignar tareas y dar seguimiento al trabajo de un equipo.

## Tecnologías

- Django
- Python
- PostgreSQL
- SQL
- Bootstrap
- JavaScript
- CSS
- HTML

## Requerimientos del sistema

### Funcionales

- Registro de usuarios
- Inicio de sesión
- Crear tareas
- Asignar tareas
- Actualizar tareas
- Eliminar tareas

## No funcionales

- Interfaz responsiva
- Validación de formularios
- Persistencia de datos
- Código documentado

## Reglas de negocio

- Un usuario debe estar registrado para iniciar sesión.
- Solo los administradores pueden asignar tareas.
- Cada tarea debe tener título, descripción, estado y responsable.
- El estado de una tarea puede ser: pendiente, en progreso o completada.

## Casos de uso

### Caso de uso 1: Registro de usuario

Actor: visitante
Flujo:

1. Ingresa sus datos.
2. El sistema valida la información.
3. El sistema registra al usuario.

### Caso de uso 2: Inicio de sesión

Actor: usuario
Flujo:

1. Ingresa nombre de usuario y contraseña.
2. El sistema valida credenciales.
3. El usuario accede al sistema.

### Caso de uso 3: Asignar tarea

Actor: administrador
Flujo:

1. Selecciona un usuario.
2. Crea una tarea.
3. La asigna al usuario.

## Diagrama de flujo

![Diagrama de flujo](docs/img/diagrama-flujo.png)